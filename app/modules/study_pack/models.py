from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    Text,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base


class StudyPack(Base):
    __tablename__ = "study_packs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    upload_id: Mapped[int | None] = mapped_column(
        ForeignKey("uploads.id"),
        nullable=True,
    )

    title: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    summary: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    difficulty: Mapped[str] = mapped_column(
        Text,
        default="Medium",
    )

    topics: Mapped[str] = mapped_column(
        Text,
        default="[]",
    )

    key_points: Mapped[str] = mapped_column(
        Text,
        default="[]",
    )

    study_guide: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    smart_study: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    flashcards: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    assessment: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    mastery_score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship(
        "User",
        back_populates="study_packs",
    )

    upload = relationship(
        "Upload",
        back_populates="study_pack",
    )
