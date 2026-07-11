from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_uploads: int
    total_study_packs: int
    total_flashcards: int
    total_assessments: int

    total_correct: int
    total_wrong: int
    mastery_score: float

    last_activity: str
    streak_days: int

    insight: str
