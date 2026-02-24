import anthropic
from app.tool_executer import execute_tool
client = anthropic.Anthropic(api_key="sk-075e915cb0ef4e78839a06de53da7d64")


tools = [
    {
        "name": "insert_task",
        "description": "Insert a new task",
        "input_schema": {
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
        "description": "Read all task",
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    }
]

def chat(prompt):
    messages = [{"role": "user", "content": prompt}]

    response = client.messages.create(
        model="claude-sonnet-3-5",
        max_tokens=300,
        messages=messages,
        tools=tools
    )

    tool_used = False

    for block in response.content:
        if block.type == "tool_use":
            tool_used = True
            name = block.name
            args = block.input

            result = execute_tool(name, args)

            print("Tool executed:", name)
            print("Result:", result)

    if not tool_used:
        print(response.content[0].text)



chat("Create a task with title as first and description as first prompt")
chat("Show all tasks")