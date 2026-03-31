from pydantic import BaseModel
from typing import Optional

class Task(BaseModel):
    title: str
    description: str
    status: str

class TaskUpdate(BaseModel):
    status: Optional[str] = None
    description: Optional[str] = None

