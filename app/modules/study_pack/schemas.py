from datetime import datetime
from pydantic import BaseModel


class StudyPackResponse(BaseModel):
    id: int
    title: str
    summary: str
    key_points: str
    flashcards: str
    quiz: str
    difficulty: str
    topics: str
    created_at: datetime

    class Config:
        from_attributes = True
