from pydantic import BaseModel
from typing import List, Optional


class InterviewStart(BaseModel):
    topic: Optional[str] = None


class InterviewMessage(BaseModel):
    role: str
    content: str


class InterviewResponse(BaseModel):
    session_id: str
    current_stage: int
    total_stages: int
    question: str
    messages: List[InterviewMessage] = []
    is_complete: bool = False


class InterviewGenerateRequest(BaseModel):
    session_id: str
    title: Optional[str] = None
    anonymity_level: str = "level_1"
