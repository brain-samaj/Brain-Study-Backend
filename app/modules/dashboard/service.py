from sqlalchemy import func
from sqlalchemy.orm import Session

from app.modules.users.models import User
from app.modules.uploads.models import Upload
from app.modules.study_pack.models import StudyPack
from app.modules.flashcards.models import Flashcard
from app.modules.assessment.models import Assessment
from app.modules.progress.models import Progress


def get_dashboard(db: Session, user: User):

    uploads = (
        db.query(func.count(Upload.id))
        .filter(Upload.user_id == user.id)
        .scalar()
        or 0
    )

    study_packs_count = (
        db.query(func.count(StudyPack.id))
        .filter(StudyPack.user_id == user.id)
        .scalar()
        or 0
    )

    flashcards = (
        db.query(func.count(Flashcard.id))
        .filter(Flashcard.user_id == user.id)
        .scalar()
        or 0
    )

    assessments = (
        db.query(func.count(Assessment.id))
        .filter(Assessment.user_id == user.id)
        .scalar()
        or 0
    )

    progress = (
        db.query(Progress)
        .filter(Progress.user_id == user.id)
        .all()
    )

    total_correct = sum(p.correct_answers for p in progress)
    total_wrong = sum(p.wrong_answers for p in progress)

    mastery = (
        int(
            sum(p.mastery_score for p in progress)
            / len(progress)
        )
        if progress
        else 0
    )

    last_activity = max(
        (p.last_studied_at for p in progress),
        default=None,
    )

    packs = (
        db.query(StudyPack)
        .filter(StudyPack.user_id == user.id)
        .order_by(StudyPack.id.desc())
        .all()
    )

    study_packs = []

    for pack in packs:
        study_packs.append(
            {
                "id": pack.id,
                "title": pack.title,
                "summary": getattr(pack, "summary", ""),
                "difficulty": getattr(pack, "difficulty", "Medium"),
                "topics": (
                    [t.strip() for t in pack.topics.split(",")]
                    if isinstance(pack.topics, str)
                    else pack.topics or []
                ),
                "created_at": pack.created_at,
            }
        )

    return {
        "total_uploads": uploads,
        "total_study_packs": study_packs_count,
        "total_flashcards": flashcards,
        "total_assessments": assessments,
        "total_correct": total_correct,
        "total_wrong": total_wrong,
        "mastery_score": mastery,
        "last_activity": last_activity,
        "streak_days": 0,
        "insight": (
            "Excellent progress! Keep studying."
            if mastery >= 70
            else "Upload more materials to improve your mastery."
        ),
        "study_packs": study_packs,
    }
