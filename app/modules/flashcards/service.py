import json

from sqlalchemy.orm import Session

from app.modules.flashcards.models import Flashcard
from app.modules.study_pack.models import StudyPack
from app.modules.users.models import User


def generate_flashcards(
    db: Session,
    study_pack_id: int,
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
        cards = json.loads(pack.flashcards)
    except Exception:
        cards = []

    created = []

    for card in cards:

        flashcard = Flashcard(
            user_id=user.id,
            study_pack_id=pack.id,
            question=card.get("question", ""),
            answer=card.get("answer", ""),
        )

        db.add(flashcard)
        created.append(flashcard)

    db.commit()

    return created


def get_flashcards(
    db: Session,
    study_pack_id: int,
    user: User,
):
    return (
        db.query(Flashcard)
        .filter(
            Flashcard.study_pack_id == study_pack_id,
            Flashcard.user_id == user.id,
        )
        .all()
    )
