from datetime import datetime
from pydantic import BaseModel


class AssessmentResponse(BaseModel):
    id: int
    title: str
    duration_minutes: int
    question_type: str
    total_questions: int
    questions: str
    created_at: datetime

    class Config:
        from_attributes = True
