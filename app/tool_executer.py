from app.storage import load_data, create_issues

def execute_tool(name, args):
    if(name == "getList"):
        return load_data()
    elif(name == "insert_task"):
        payload = {}
        payload.title = args["title"]
        payload.description = args["description"]
        payload.priority = args.get("priority") or "low"
        create_issues(payload)
        return "Sucessfully uploaded"