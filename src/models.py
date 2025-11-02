from pydantic import BaseModel

class Task(BaseModel):
    text: str = None
    is_done: bool = False

