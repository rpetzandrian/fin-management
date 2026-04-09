"""Base repository implementation — generic CRUD with soft delete."""

from datetime import UTC, datetime
from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.base import BaseSQLModel

ModelType = TypeVar("ModelType", bound=BaseSQLModel)


class BaseRepositoryImpl(Generic[ModelType]):
    """
    Concrete repository implementation using SQLAlchemy async sessions.

    Provides generic CRUD operations + soft delete for any ORM model.
    Subclass this and set `model_class` to use.
    """

    def __init__(self, session: AsyncSession, model_class: type[ModelType]):
        self.session = session
        self.model_class = model_class

    async def create(self, entity: ModelType) -> ModelType:
        """Persist a new entity."""
        self.session.add(entity)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def get_by_id(self, entity_id: UUID) -> ModelType | None:
        """Get a single entity by ID (excludes soft-deleted)."""
        stmt = select(self.model_class).where(
            self.model_class.id == entity_id,
            self.model_class.deleted_at.is_(None),
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 100) -> list[ModelType]:
        """Get all entities with pagination (excludes soft-deleted)."""
        stmt = (
            select(self.model_class)
            .where(self.model_class.deleted_at.is_(None))
            .offset(skip)
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def update(self, entity_id: UUID, data: dict) -> ModelType | None:
        """Update entity fields by ID."""
        data["updated_at"] = datetime.now(UTC)
        stmt = (
            update(self.model_class)
            .where(
                self.model_class.id == entity_id,
                self.model_class.deleted_at.is_(None),
            )
            .values(**data)
            .returning(self.model_class)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def soft_delete(self, entity_id: UUID) -> bool:
        """Mark entity as deleted (BR-08: no permanent deletion)."""
        stmt = (
            update(self.model_class)
            .where(
                self.model_class.id == entity_id,
                self.model_class.deleted_at.is_(None),
            )
            .values(deleted_at=datetime.now(UTC))
        )
        result = await self.session.execute(stmt)
        return result.rowcount > 0
