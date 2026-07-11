from datetime import datetime
from pydantic import BaseModel


class FlashcardResponse(BaseModel):
    id: int
    question: str
    answer: str
    is_correct: bool
    review_count: int
    created_at: datetime

    class Config:
        from_attributes = True


class FlashcardReview(BaseModel):
    is_correct: bool
