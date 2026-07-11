from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.study_pack import service

router = APIRouter(
    prefix="/study-packs",
    tags=["Study Packs"],
)


@router.post("/generate/{upload_id}")
def generate(
    upload_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.create_study_pack_from_upload(
        db,
        upload_id,
        user,
    )


@router.get("")
def list_study_packs(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_user_study_packs(
        db,
        user,
    )


@router.get("/{study_pack_id}")
def get_study_pack(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    pack = service.get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise HTTPException(
            status_code=404,
            detail="Study Pack not found",
        )

    return pack


# -----------------------------
# STUDY GUIDE
# -----------------------------
@router.get("/{study_pack_id}/study-guide")
def study_guide(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_study_guide(
        db,
        study_pack_id,
        user,
    )


# -----------------------------
# SMART STUDY
# -----------------------------
@router.get("/{study_pack_id}/smart-study")
def smart_study(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_smart_study(
        db,
        study_pack_id,
        user,
    )


# -----------------------------
# FLASHCARDS
# -----------------------------
@router.get("/{study_pack_id}/flashcards")
def flashcards(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_flashcards(
        db,
        study_pack_id,
        user,
    )


# -----------------------------
# GENERATE AI ASSESSMENT
# -----------------------------
@router.post("/{study_pack_id}/assessment")
def assessment(
    study_pack_id: int,
    request: dict[str, Any],
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.generate_assessment(
        db=db,
        study_pack_id=study_pack_id,
        user=user,
        settings=request,
    )


# -----------------------------
# DELETE MATERIAL
# -----------------------------
@router.delete("/{study_pack_id}")
def delete_material(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    deleted = service.delete_study_pack(
        db,
        study_pack_id,
        user,
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Study Pack not found",
        )

    return {
        "message": "Material deleted successfully."
    }


@router.delete("/{study_pack_id}")
def delete_study_pack(
    study_pack_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.delete_study_pack(
        db,
        study_pack_id,
        user,
    )


# -----------------------------
# AI THEORY MARKING
# -----------------------------
@router.post("/{study_pack_id}/assessment/mark")
def mark_assessment(
    study_pack_id: int,
    request: dict[str, Any],
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.mark_assessment(
        db=db,
        study_pack_id=study_pack_id,
        user=user,
        submission=request,
    )


# -----------------------------
# AI TUTOR
# -----------------------------
@router.post("/{study_pack_id}/tutor")
def ai_tutor(
    study_pack_id: int,
    request: dict[str, Any],
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.ai_tutor(
        db=db,
        study_pack_id=study_pack_id,
        user=user,
        request=request,
    )

