from pydantic import BaseModel


class StudyPlanRequest(BaseModel):
    title: str
    exam_date: str
    daily_hours: int
    subjects: list[str]
