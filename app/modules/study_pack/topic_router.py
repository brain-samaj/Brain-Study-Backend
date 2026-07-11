from pydantic import BaseModel
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.users.models import User
from app.modules.study_pack import service

router = APIRouter(
    prefix="/topics",
    tags=["Topics"],
)


class TopicRequest(BaseModel):
    title: str
    description: str


@router.post("/generate")
def generate_topic(
    request: TopicRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    topic = f"{request.title}\n\n{request.description}"

    return service.create_study_pack_from_text(
        db=db,
        topic=topic,
        user=user,
    )
