from pathlib import Path
import json
import uuid
from app.schemas import create_issue, issue_status

DATA_DIR = Path('data')

DATA_FILE = DATA_DIR / "issues.json"

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE, 'r') as f:
            issues_data = f.read()
            if issues_data.strip():
                return json.loads(issues_data)
    return []

def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok= True)
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

async def create_issues(payload: create_issue):
    issues = load_data()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "status": issue_status.open,
        "priority": payload.priority
    }
    issues.append(new_issue)
    save_data(issues)
    return new_issue