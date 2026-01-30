from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class CardData(BaseModel):
    context: str
    challenge: str
    action: str
    result: str
    lesson: str
    tech_stack: List[str] = []
    crisis_types: List[str] = []


class CardResponse(BaseModel):
    id: int
    post_id: int
    unique_slug: str
    card_data: CardData
    og_image_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
