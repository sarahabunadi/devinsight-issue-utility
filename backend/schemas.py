from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field

PriorityType = Literal["low", "medium", "high", "critical"]
StatusType = Literal["Draft", "Open", "InProgress", "Resolved", "Rejected"]


class IssueCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    description: str = Field(default="", max_length=2000)
    priority: PriorityType = "medium"


class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=120)
    description: Optional[str] = Field(default=None, max_length=2000)
    priority: Optional[PriorityType] = None
    status: Optional[StatusType] = None


class IssueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    priority: str
    status: str
    created_at: datetime
    updated_at: datetime
