from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.study_pack.models import StudyPack


router = APIRouter(
    prefix="/material",
    tags=["Material"],
)


@router.get("/{study_pack_id}")
def get_material(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):

    pack = (
        db.query(StudyPack)
        .filter(
            StudyPack.id == study_pack_id,
            StudyPack.user_id == user.id,
        )
        .first()
    )

    if not pack:
        raise HTTPException(
            status_code=404,
            detail="Study material not found.",
        )

    return {
        "id": pack.id,
        "title": pack.title,
        "summary": getattr(pack, "summary", ""),
        "difficulty": getattr(pack, "difficulty", "Medium"),
        "topics": (
            [t.strip() for t in pack.topics.split(",")]
            if isinstance(pack.topics, str)
            else pack.topics or []
        ),
        "study_guide": getattr(pack, "study_guide", ""),
        "smart_study": getattr(pack, "smart_study", ""),
        "created_at": pack.created_at,
    }
