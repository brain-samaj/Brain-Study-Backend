from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.study_planner.schemas import StudyPlanRequest
from app.modules.study_planner.service import create_study_plan
from app.modules.users.models import User

router = APIRouter(
    prefix="/study-planner",
    tags=["Study Planner"],
)


@router.post("")
def generate_plan(
    request: StudyPlanRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return create_study_plan(
        db=db,
        user=user,
        title=request.title,
        exam_date=request.exam_date,
        daily_hours=request.daily_hours,
        subjects=request.subjects,
    )
