from datetime import datetime

from sqlalchemy import Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Progress(Base):
    __tablename__ = "progress"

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

    flashcards_reviewed: Mapped[int] = mapped_column(Integer, default=0)
    assessments_taken: Mapped[int] = mapped_column(Integer, default=0)

    correct_answers: Mapped[int] = mapped_column(Integer, default=0)
    wrong_answers: Mapped[int] = mapped_column(Integer, default=0)

    mastery_score: Mapped[int] = mapped_column(Integer, default=0)  # 0–100

    last_studied_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship("User")
    study_pack = relationship("StudyPack")
