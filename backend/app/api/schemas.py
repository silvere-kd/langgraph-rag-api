# backend/app/api/schemas.py

from pydantic import BaseModel, Field
from typing import List

class CreateSessionOut(BaseModel):
    session_id: str

class ChatIn(BaseModel):
    session_id: str = Field(..., description="Existing session id")
    message: str

class ChatOut(BaseModel):
    session_id: str
    answer: str
    sources: List[str] = None

class DocumentIn(BaseModel):
    title: str
    content: str

class DocumentOut(BaseModel):
    id: int
    title: str
