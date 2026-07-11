import json

from sqlalchemy.orm import Session

from app.core.config import settings
from app.modules.study_planner.models import StudyPlanner
from app.modules.users.models import User
from app.services.groq import ask_groq


def create_study_plan(
    db: Session,
    user: User,
    title: str,
    exam_date: str,
    daily_hours: int,
    subjects: list[str],
):

    prompt = f"""
You are an expert educational planner.

Create a COMPLETE day-by-day study timetable.

Student Goal:
{title}

Exam Date:
{exam_date}

Subjects:
{", ".join(subjects)}

Available Study Time:
{daily_hours} hours every day.

Return ONLY valid JSON.

Format:

{{
    "overview":"...",
    "days":[
        {{
            "day":"Monday",
            "tasks":[
                {{
                    "subject":"Physics",
                    "topic":"Kinematics",
                    "activity":"Study Guide",
                    "duration":"45 mins"
                }}
            ]
        }}
    ]
}}

Do not write markdown.
Do not explain.
Return only JSON.
"""

    ai = ask_groq(prompt)

    try:
        plan = json.loads(ai)
    except Exception:
        plan = {
            "overview": ai,
            "days": [],
        }

    study_plan = StudyPlanner(
        user_id=user.id,
        title=title,
        exam_date=exam_date,
        subjects=json.dumps(subjects),
        daily_hours=daily_hours,
        plan_json=json.dumps(plan),
    )

    db.add(study_plan)
    db.commit()
    db.refresh(study_plan)

    return study_plan
