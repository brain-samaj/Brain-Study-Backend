from datetime import datetime
from pydantic import BaseModel


class ProgressResponse(BaseModel):
    id: int
    flashcards_reviewed: int
    assessments_taken: int
    correct_answers: int
    wrong_answers: int
    mastery_score: int
    last_studied_at: datetime

    class Config:
        from_attributes = True
