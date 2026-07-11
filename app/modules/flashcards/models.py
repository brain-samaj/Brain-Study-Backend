from datetime import datetime

from sqlalchemy import Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Flashcard(Base):
    __tablename__ = "flashcards"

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

    question: Mapped[str] = mapped_column(String(500))
    answer: Mapped[str] = mapped_column(String(1000))

    is_correct: Mapped[bool] = mapped_column(Boolean, default=False)

    review_count: Mapped[int] = mapped_column(Integer, default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship("User")
    study_pack = relationship("StudyPack")
