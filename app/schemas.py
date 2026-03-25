from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    day: str
    duration: int


class TaskResponse(TaskCreate):
    id: int

    class Config:
        from_attributes = True   # 