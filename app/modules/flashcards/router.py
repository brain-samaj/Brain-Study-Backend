from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.flashcards import service

router = APIRouter(
    prefix="/flashcards",
    tags=["Flashcards"],
)


@router.post("/generate/{study_pack_id}")
def generate_flashcards(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.generate_flashcards(
        db,
        study_pack_id,
        user,
    )


@router.get("/{study_pack_id}")
def get_flashcards(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_flashcards(
        db,
        study_pack_id,
        user,
    )
