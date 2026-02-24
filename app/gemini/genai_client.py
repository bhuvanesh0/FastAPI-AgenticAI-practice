import time
import random
from google import genai
from google.genai import errors
from app.tool_executer import execute_tool


# Initialize the client with a custom timeout to be more robust
client = genai.Client(
    api_key="YOUR_KEY",
    # Increase timeout significantly to allow for slow handshakes
    http_options={'timeout': 60.0} 
)

tools = [{
    "function_declarations": [
        {
            "name": "insert_task",
            "description": "Insert a new task",
            "parameters": {
                "type": "object",
                "properties": {
                     "title": {"type": "string"},
                    "description": {"type": "string"},
                    "priority": {"type": "string"}
                },
                "required": ["title", "description"]
            }
        },
        {
            "name": "getList",
            "description": "Read all tasks",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    ]}]

def chat(prompt, max_retries=5):
    retries = 0
    while retries < max_retries:
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash", # Note: use 2.0 or 1.5 if 3.0 quota is too tight
                contents=prompt,
                config={"tools": tools}
            )

            candidate = response.candidates[0]
            part = candidate.content.parts[0]

            if hasattr(part, "function_call"):
                name = part.function_call.name
                args = dict(part.function_call.args)
                result = execute_tool(name, args)
                print(f"Tool: {name} | Result: {result}")
            else:
                print("Response:", response.text)
            
            # If successful, break the loop
            break

        except errors.ClientError as e:
            if "429" in str(e):
                retries += 1
                # Wait: (2^retries) + a little bit of random "jitter"
                wait_time = (2 ** retries) + random.random()
                print(f"⚠️ Rate limit hit. Retrying in {wait_time:.2f} seconds...")
                time.sleep(wait_time)
            else:
                # If it's a different error (like 400 or 500), just raise it
                raise e

# Main Execution with a small delay between tasks
chat("Create a task with title as first and description as first prompt")

# Adding a manual 2-second "cooldown" between different logic flows
time.sleep(2) 

chat("Show all tasks")