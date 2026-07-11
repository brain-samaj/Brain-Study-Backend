from datetime import datetime

from sqlalchemy.orm import Session

from app.modules.progress.models import Progress
from app.modules.users.models import User


def get_progress(
    db: Session,
    study_pack_id: int,
    user: User,
):
    progress = (
        db.query(Progress)
        .filter(
            Progress.study_pack_id == study_pack_id,
            Progress.user_id == user.id,
        )
        .first()
    )

    if not progress:
        progress = Progress(
            user_id=user.id,
            study_pack_id=study_pack_id,
        )
        db.add(progress)
        db.commit()
        db.refresh(progress)

    return progress


def update_progress(
    db: Session,
    study_pack_id: int,
    correct: int,
    wrong: int,
    flashcards_reviewed: int,
    assessments_taken: int,
    user: User,
):
    progress = get_progress(
        db,
        study_pack_id,
        user,
    )

    progress.correct_answers += correct
    progress.wrong_answers += wrong
    progress.flashcards_reviewed += flashcards_reviewed
    progress.assessments_taken += assessments_taken

    total = progress.correct_answers + progress.wrong_answers

    if total > 0:
        progress.mastery_score = int(
            (progress.correct_answers / total) * 100
        )

    progress.last_studied_at = datetime.utcnow()

    db.commit()
    db.refresh(progress)

    return progress


def list_progress(
    db: Session,
    user: User,
):
    return (
        db.query(Progress)
        .filter(Progress.user_id == user.id)
        .order_by(Progress.last_studied_at.desc())
        .all()
    )
