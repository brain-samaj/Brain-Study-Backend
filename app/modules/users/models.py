from datetime import datetime
import uuid

from sqlalchemy import Boolean, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
    )

    username: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    role: Mapped[str] = mapped_column(
        String(50),
        default="student",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    # ==========================
    # Relationships
    # ==========================

    uploads = relationship(
        "Upload",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    study_packs = relationship(
        "StudyPack",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    flashcards = relationship(
        "Flashcard",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    assessments = relationship(
        "Assessment",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    progress = relationship(
        "Progress",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    study_plans = relationship(
        "StudyPlanner",
        back_populates="user",
        cascade="all, delete-orphan",
    )
