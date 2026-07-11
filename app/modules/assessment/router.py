from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.assessment import service

router = APIRouter(
    prefix="/assessments",
    tags=["Assessments"],
)


class AssessmentRequest(BaseModel):
    study_pack_id: int
    duration_minutes: int
    question_type: str
    total_questions: int


@router.post("/generate")
def generate_assessment(
    request: AssessmentRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.generate_assessment(
        db=db,
        study_pack_id=request.study_pack_id,
        duration_minutes=request.duration_minutes,
        question_type=request.question_type,
        total_questions=request.total_questions,
        user=user,
    )


@router.get("")
def get_assessments(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_assessments(
        db,
        user,
    )
