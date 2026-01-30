from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class PostCreate(BaseModel):
    title: str
    content: str
    writing_mode: str = "free_writing"
    anonymity_level: str = "level_1"
    tags: List[str] = []


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    anonymity_level: Optional[str] = None
    status: Optional[str] = None


class PostAIAnalysisResponse(BaseModel):
    company_size: Optional[str] = None
    company_stage: Optional[str] = None
    industry: Optional[str] = None
    tech_stack: List[str] = []
    architecture: Optional[str] = None
    crisis_types: List[str] = []
    root_cause: Optional[str] = None
    decision_taken: Optional[str] = None
    outcome: Optional[str] = None
    lesson_summary: Optional[str] = None
    confidence_score: Optional[int] = None

    class Config:
        from_attributes = True


class AuthorResponse(BaseModel):
    id: int
    username: str
    level: str

    class Config:
        from_attributes = True


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    writing_mode: str
    anonymity_level: str
    status: str
    view_count: int
    helpful_count: int
    created_at: datetime
    author: Optional[AuthorResponse] = None
    ai_analysis: Optional[PostAIAnalysisResponse] = None
    tags: List[str] = []
    has_card: bool = False

    class Config:
        from_attributes = True


class PostListResponse(BaseModel):
    posts: List[PostResponse]
    total: int
    page: int
    page_size: int


class PostFilterParams(BaseModel):
    tech_stack: Optional[str] = None
    crisis_type: Optional[str] = None
    company_size: Optional[str] = None
    industry: Optional[str] = None
    page: int = 1
    page_size: int = 20
