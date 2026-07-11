import json

from sqlalchemy.orm import Session

from app.modules.study_pack.models import StudyPack
from app.modules.study_pack.ai_engine import (
    generate_study_pack,
    generate_assessment as ai_generate_assessment,
)
from app.modules.uploads.models import Upload
from app.modules.users.models import User


def _save_ai_result(
    db: Session,
    user: User,
    upload_id,
    ai: dict,
):

    study_pack = StudyPack(
        user_id=user.id,
        upload_id=upload_id,

        title=ai.get("title", ""),

        summary=ai.get("summary", ""),

        difficulty=ai.get("difficulty", "Medium"),

        topics=json.dumps(
            ai.get("topics", [])
        ),

        key_points=json.dumps(
            ai.get("key_points", [])
        ),

        study_guide=json.dumps(
            ai.get("study_guide", {})
        ),

        smart_study=json.dumps(
            ai.get("smart_study", {})
        ),

        flashcards=json.dumps(
            ai.get("flashcards", [])
        ),

        assessment=json.dumps(
            ai.get("assessment", [])
        ),

        mastery_score=0,
    )

    db.add(study_pack)
    db.commit()
    db.refresh(study_pack)

    return study_pack


def create_study_pack_from_upload(
    db: Session,
    upload_id: int,
    user: User,
):

    upload = (
        db.query(Upload)
        .filter(
            Upload.id == upload_id,
            Upload.user_id == user.id,
        )
        .first()
    )

    if not upload:
        raise Exception("Upload not found")

    ai = generate_study_pack(
        upload.text_content
    )

    return _save_ai_result(
        db=db,
        user=user,
        upload_id=upload.id,
        ai=ai,
    )


def create_study_pack_from_text(
    db: Session,
    topic: str,
    user: User,
):

    ai = generate_study_pack(topic)

    return _save_ai_result(
        db=db,
        user=user,
        upload_id=None,
        ai=ai,
    )


def get_user_study_packs(
    db: Session,
    user: User,
):
    return (
        db.query(StudyPack)
        .filter(
            StudyPack.user_id == user.id
        )
        .order_by(
            StudyPack.created_at.desc()
        )
        .all()
    )


def get_study_pack_by_id(
    db: Session,
    study_pack_id: int,
    user: User,
):
    return (
        db.query(StudyPack)
        .filter(
            StudyPack.id == study_pack_id,
            StudyPack.user_id == user.id,
        )
        .first()
    )



def get_study_guide(
    db: Session,
    study_pack_id: int,
    user: User,
):

    pack = get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise Exception(
            "Study pack not found"
        )

    guide = {}

    try:

        if pack.study_guide:
            guide = json.loads(
                pack.study_guide
            )

    except Exception:

        guide = {}

    if not guide:

        material = []

        if pack.summary:
            material.append(pack.summary)

        if pack.key_points:
            material.append(pack.key_points)

        if pack.topics:
            material.append(pack.topics)

        ai = generate_study_pack(
            "\n\n".join(material)
        )

        guide = ai.get(
            "study_guide",
            {}
        )

        pack.study_guide = json.dumps(
            guide
        )

        db.commit()
        db.refresh(pack)

    return {
        "title": pack.title,
        "study_guide": guide,
    }


def get_smart_study(
    db: Session,
    study_pack_id: int,
    user: User,
):

    pack = get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise Exception(
            "Study pack not found"
        )

    return {
        "title": pack.title,
        "smart_study": json.loads(
            pack.smart_study or "{}"
        ),
    }


def generate_assessment(
    db: Session,
    study_pack_id: int,
    user: User,
    settings: dict,
):

    pack = get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise Exception(
            "Study pack not found"
        )

    material = []

    if pack.study_guide:
        material.append(pack.study_guide)

    if pack.key_points:
        material.append(pack.key_points)

    if pack.summary:
        material.append(pack.summary)

    questions = ai_generate_assessment(
        "\n\n".join(material),
        settings,
    )

    return {
        "title": pack.title,
        "settings": settings,
        "questions": questions,
    }


def delete_study_pack(
    db: Session,
    study_pack_id: int,
    user: User,
):

    pack = get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise Exception(
            "Study pack not found"
        )

    db.delete(pack)

    db.commit()

    return {
        "message": "Study material deleted successfully."
    }


from app.modules.study_pack.ai_engine import (
    get_client,
)

def mark_assessment(
    db: Session,
    study_pack_id: int,
    user: User,
    submission: dict,
):

    pack = get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise Exception(
            "Study pack not found"
        )

    client = get_client()

    prompt = f"""
You are Brain Study AI Examiner.

Mark the student's assessment.

Study Material:

{pack.summary}

{pack.key_points}

{pack.study_guide}

Student Submission:

{submission}

Instructions:

For every question return:

question

student_answer

correct_answer

score

maximum_score

feedback

mistakes

improvement

Then return:

total_score

maximum_score

percentage

grade

strengths

weaknesses

revision_plan

Return JSON ONLY.

No markdown.

No explanation.

No extra text.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[
            {
                "role":"system",
                "content":"You are an expert examiner."
            },
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    content = response.choices[0].message.content

    from app.modules.study_pack.ai_engine import extract_json

    return json.loads(
        extract_json(content)
    )


def ai_tutor(
    db: Session,
    study_pack_id: int,
    user: User,
    request: dict,
):

    pack = get_study_pack_by_id(
        db,
        study_pack_id,
        user,
    )

    if not pack:
        raise Exception(
            "Study pack not found"
        )

    question = request.get(
        "question",
        ""
    ).strip()

    if not question:
        raise Exception(
            "Question is required."
        )

    client = get_client()

    prompt = f"""
You are Brain Study AI.

You are NOT a chatbot.

You are a PROFESSIONAL PRIVATE TEACHER.

Teach the student exactly like an excellent human teacher.

Subject:
{pack.title}

Summary:
{pack.summary}

Key Points:
{pack.key_points}

Study Guide:
{pack.study_guide}

Student Question:

{question}

Rules:

1. Answer ONLY from the uploaded study material.

2. If the student requests another example,
create a NEW example.

3. If Mathematics:

- solve step by step
- explain every step
- explain every formula
- explain every symbol
- explain shortcuts
- show answer verification

4. If Physics:

- derive equations
- explain units
- explain formulas
- explain applications

5. If Chemistry:

- explain reactions
- explain equations
- explain mechanisms

6. If Biology:

- explain processes
- explain structures
- explain functions

7. If Computer Science:

- explain code
- explain syntax
- explain algorithms

8. If History:

- explain events
- explain causes
- explain effects

Return JSON ONLY.

{
    "answer":"",
    "examples":[],
    "important_points":[],
    "common_mistakes":[],
    "exam_tip":"",
    "next_question":""
}

No markdown.

No extra text.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": "You are Brain Study AI."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    from app.modules.study_pack.ai_engine import extract_json

    return json.loads(
        extract_json(content)
    )

