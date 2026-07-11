import json

from sqlalchemy.orm import Session

from app.modules.assessment.models import Assessment
from app.modules.study_pack.models import StudyPack
from app.modules.users.models import User


def generate_assessment(
    db: Session,
    study_pack_id: int,
    duration_minutes: int,
    question_type: str,
    total_questions: int,
    user: User,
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
        raise Exception("Study pack not found")

    try:
        questions = json.loads(pack.quiz)
    except Exception:
        questions = []

    questions = questions[:total_questions]

    assessment = Assessment(
        user_id=user.id,
        study_pack_id=pack.id,
        title=f"{pack.title} Assessment",
        duration_minutes=duration_minutes,
        question_type=question_type,
        total_questions=len(questions),
        questions=json.dumps(questions),
    )

    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    return assessment


def get_assessments(
    db: Session,
    user: User,
):
    return (
        db.query(Assessment)
        .filter(Assessment.user_id == user.id)
        .order_by(Assessment.created_at.desc())
        .all()
    )
