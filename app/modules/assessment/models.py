from datetime import datetime

from sqlalchemy import Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Assessment(Base):
    __tablename__ = "assessments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    user_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )

    study_pack_id: Mapped[int] = mapped_column(
        ForeignKey("study_packs.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(String(255))

    duration_minutes: Mapped[int] = mapped_column(Integer)
    question_type: Mapped[str] = mapped_column(String(50))  # objective | theory
    total_questions: Mapped[int] = mapped_column(Integer)

    questions: Mapped[str] = mapped_column(Text)  # JSON string

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship("User")
    study_pack = relationship("StudyPack")
