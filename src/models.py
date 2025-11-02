from pydantic import BaseModel
import time

class Note(BaseModel):
    title: str = None
    content: str = None

