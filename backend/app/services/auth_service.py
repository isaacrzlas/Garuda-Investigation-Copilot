from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.auth import LoginResponse, UserRead
from app.services.permission_service import permissions_for_role
from app.utils.security import create_access_token, hash_password, verify_password


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def ensure_default_users(self) -> None:
        exists = self.db.scalar(select(User.id).limit(1))
        if exists:
            return
        users = [
            User(
                email="admin@garuda.local",
                full_name="Garuda Super Administrator",
                role="Super Administrator",
                password_hash=hash_password("garuda"),
            ),
            User(
                email="investigator@garuda.local",
                full_name="Demo Investigating Officer",
                role="Investigating Officer",
                password_hash=hash_password("garuda"),
            ),
        ]
        self.db.add_all(users)
        self.db.commit()

    def authenticate(self, email: str, password: str) -> LoginResponse | None:
        self.ensure_default_users()
        user = self.db.scalar(select(User).where(User.email == email, User.is_active.is_(True)))
        if not user or not verify_password(password, user.password_hash):
            return None
        return LoginResponse(
            access_token=create_access_token(str(user.id), user.role),
            user=self.to_user_read(user),
        )

    def get_user(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)

    def to_user_read(self, user: User) -> UserRead:
        return UserRead(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            role=user.role,
            permissions=permissions_for_role(user.role),
        )
