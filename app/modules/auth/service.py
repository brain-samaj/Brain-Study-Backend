from sqlalchemy.orm import Session

from app.modules.auth.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.modules.users.models import User
from app.modules.users.repository import UserRepository

repository = UserRepository()


class AuthService:

    def register(
        self,
        db: Session,
        email: str,
        username: str,
        full_name: str,
        password: str,
    ):

        existing = repository.get_by_email(db, email)

        if existing:
            raise ValueError("Email already exists")

        user = User(
            email=email,
            username=username,
            full_name=full_name,
            hashed_password=hash_password(password),
        )

        repository.create(db, user)

        return create_access_token(user.id)

    def login(
        self,
        db: Session,
        email: str,
        password: str,
    ):

        user = repository.get_by_email(db, email)

        if not user:
            raise ValueError("Invalid credentials")

        if not verify_password(
            password,
            user.hashed_password,
        ):
            raise ValueError("Invalid credentials")

        return create_access_token(user.id)
