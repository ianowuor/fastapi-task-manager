from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TaskCreate(BaseModel):
    title: str
    description: str
    completed: bool = False



class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    completed: bool


    class Config:
        orm_mode = True