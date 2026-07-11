from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.progress import service

router = APIRouter(
    prefix="/progress",
    tags=["Progress"],
)


class ProgressUpdateRequest(BaseModel):
    study_pack_id: int
    correct: int = 0
    wrong: int = 0
    flashcards_reviewed: int = 0
    assessments_taken: int = 0


@router.post("/update")
def update_progress(
    request: ProgressUpdateRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.update_progress(
        db=db,
        study_pack_id=request.study_pack_id,
        correct=request.correct,
        wrong=request.wrong,
        flashcards_reviewed=request.flashcards_reviewed,
        assessments_taken=request.assessments_taken,
        user=user,
    )


@router.get("")
def get_progress(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.list_progress(
        db,
        user,
    )
