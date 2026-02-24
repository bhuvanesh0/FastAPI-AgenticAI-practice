import uuid
from fastapi import APIRouter, exceptions, status, HTTPException
from app.schemas import create_issue, update_issue, issue_out, issue_status
from app.storage import save_data, load_data

router = APIRouter(prefix='/api/v1/issues', tags=['issues'])

@router.get('/', response_model= list[issue_out])
async def get_issues():
    issueList = load_data()
    return issueList

@router.post('/', response_model= issue_out, status_code= status.HTTP_201_CREATED)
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

@router.get("/{issue_id}", response_model = issue_out)
def getIssue(issue_id: str):
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Issue not found")

@router.put("/{issue_id}", response_model= issue_out)
def updateIssue(issue_id: str, payload: update_issue):
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue['id'] == issue_id:
            updated_issue = issue.copy()
            if payload.title is not None:
                updated_issue['title'] = payload.title
            if payload.description is not None:
                updated_issue['description'] = payload.description
            if payload.priority is not None:
                updated_issue['priority'] = payload.priority
            if payload.status is not None:
                updated_issue['status'] = payload.status
            issues[index] = updated_issue
            save_data(issues)
            return updated_issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Issue not found")

@router.delete("/{issue_id}", status_code= status.HTTP_204_NO_CONTENT)
def deleteIssue(issue_id: str):
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue['id'] == issue_id:
            issues.pop(index)
            save_data(issues)
            return 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Issue not found")
        