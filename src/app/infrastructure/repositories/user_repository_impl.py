"""User repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.models.user_model import UserModel
from app.infrastructure.repositories.base_repository_impl import BaseRepositoryImpl


class UserRepositoryImpl(BaseRepositoryImpl[UserModel]):
    """Concrete implementation of UserRepository using SQLAlchemy."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, UserModel)

    async def get_by_username(self, username: str) -> UserModel | None:
        """Find user by username (excludes soft-deleted)."""
        stmt = select(UserModel).where(
            UserModel.username == username,
            UserModel.deleted_at.is_(None),
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> UserModel | None:
        """Find user by email (excludes soft-deleted)."""
        stmt = select(UserModel).where(
            UserModel.email == email,
            UserModel.deleted_at.is_(None),
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
