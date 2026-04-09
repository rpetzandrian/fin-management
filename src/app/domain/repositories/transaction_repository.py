"""Abstract transaction repository interface."""

from abc import abstractmethod
from datetime import date

from app.domain.entities.transaction import CategoryEnum, Transaction
from app.domain.repositories.base import BaseRepository


class TransactionRepository(BaseRepository[Transaction]):
    """
    Transaction-specific repository port.

    Extends BaseRepository with financial query methods.
    """

    @abstractmethod
    async def get_by_category(
        self,
        category: CategoryEnum,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Transaction]:
        """Filter transactions by category (IN/OUT)."""
        ...

    @abstractmethod
    async def get_by_date_range(
        self,
        start_date: date,
        end_date: date,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Transaction]:
        """Filter transactions within a date range."""
        ...

    @abstractmethod
    async def get_by_user_id(
        self,
        user_id: str,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Transaction]:
        """Get all transactions created by a specific user."""
        ...
