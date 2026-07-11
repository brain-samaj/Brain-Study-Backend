from sqlalchemy.orm import Session

from app.modules.study_pack.models import StudyPack
from app.services.groq import ask_groq


def generate_study_guide(
    db: Session,
    study_pack_id: int,
):

    pack = (
        db.query(StudyPack)
        .filter(StudyPack.id == study_pack_id)
        .first()
    )

    if not pack:
        return None

    if getattr(pack, "study_guide", None):
        return pack.study_guide

    prompt = f"""
You are an expert university lecturer.

Teach the following material in detail.

Title:
{pack.title}

Summary:
{pack.summary}

Topics:
{pack.topics}

Explain every topic carefully.

Use headings.

Give examples.

Highlight important facts.

End with a revision summary.
"""

    guide = ask_groq(prompt)

    pack.study_guide = guide

    db.commit()

    db.refresh(pack)

    return guide
