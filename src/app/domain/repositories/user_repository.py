"""Abstract user repository interface."""

from abc import abstractmethod

from app.domain.entities.user import User
from app.domain.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """
    User-specific repository port.

    Extends BaseRepository with user-specific query methods.
    """

    @abstractmethod
    async def get_by_username(self, username: str) -> User | None:
        """Find a user by username (excludes soft-deleted)."""
        ...

    @abstractmethod
    async def get_by_email(self, email: str) -> User | None:
        """Find a user by email (excludes soft-deleted)."""
        ...
