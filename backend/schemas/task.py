from pydantic import BaseModel
from datetime import datetime


class TaskBase(BaseModel):
    title: str
    description: str = ""
    category: str
    period: str
    deadline: str = ""
    requires_photo: bool = False
    category_icon: str = "📋"


class TaskCreate(TaskBase):
    store_id: int = 1
    assigned_to: int | None = None


class TaskUpdate(BaseModel):
    status: str | None = None
    title: str | None = None
    description: str | None = None
    assigned_to: int | None = None


class TaskResponse(TaskBase):
    id: int
    store_id: int
    status: str
    assigned_to: int | None = None
    completed_at: datetime | None = None
    photo_url: str | None = None
    ai_score: int | None = None
    created_at: datetime | None = None

    class Config:
        from_attributes = True
