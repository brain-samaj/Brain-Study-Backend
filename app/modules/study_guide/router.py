from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.study_guide.service import generate_study_guide

router = APIRouter(
    prefix="/study-packs",
    tags=["Study Guide"],
)

@router.get("/{study_pack_id}/study-guide")
def get_study_guide(
    study_pack_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    guide = generate_study_guide(
        db,
        study_pack_id,
    )

    if guide is None:
        raise HTTPException(
            status_code=404,
            detail="Study pack not found.",
        )

    return {
        "study_guide": guide
    }
