"""Transaction repository implementation."""

from datetime import date

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.transaction import CategoryEnum
from app.infrastructure.models.transaction_model import TransactionModel
from app.infrastructure.repositories.base_repository_impl import BaseRepositoryImpl


class TransactionRepositoryImpl(BaseRepositoryImpl[TransactionModel]):
    """Concrete implementation of TransactionRepository using SQLAlchemy."""

    def __init__(self, session: AsyncSession):
        super().__init__(session, TransactionModel)

    async def get_by_category(
        self,
        category: CategoryEnum,
        skip: int = 0,
        limit: int = 100,
    ) -> list[TransactionModel]:
        """Filter transactions by category (IN/OUT)."""
        stmt = (
            select(TransactionModel)
            .where(
                TransactionModel.category == category,
                TransactionModel.deleted_at.is_(None),
            )
            .offset(skip)
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_date_range(
        self,
        start_date: date,
        end_date: date,
        skip: int = 0,
        limit: int = 100,
    ) -> list[TransactionModel]:
        """Filter transactions within a date range."""
        stmt = (
            select(TransactionModel)
            .where(
                TransactionModel.transaction_date >= start_date,
                TransactionModel.transaction_date <= end_date,
                TransactionModel.deleted_at.is_(None),
            )
            .offset(skip)
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user_id(
        self,
        user_id: str,
        skip: int = 0,
        limit: int = 100,
    ) -> list[TransactionModel]:
        """Get all transactions by a specific user."""
        stmt = (
            select(TransactionModel)
            .where(
                TransactionModel.user_id == user_id,
                TransactionModel.deleted_at.is_(None),
            )
            .offset(skip)
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
