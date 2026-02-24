from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class issue_status(str, Enum):
    in_progress = "in progress"
    open = "open"
    close = "close"

class issue_priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class create_issue(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=10, max_length=1000)
    priority: issue_priority = issue_priority.low

class update_issue(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(default=None, max_length=1000)
    priority: Optional[issue_priority] = None
    status: Optional[issue_status] = None

class issue_out(BaseModel):
    id: str
    title: str
    description: str
    priority: issue_priority
    status: issue_status
