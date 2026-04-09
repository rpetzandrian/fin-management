"""Abstract base repository — defines the port for data access."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar
from uuid import UUID

T = TypeVar("T")


class BaseRepository(ABC, Generic[T]):
    """
    Abstract repository interface (Port in Hexagonal Architecture).

    All concrete repositories must implement these methods.
    Soft delete is enforced — `delete()` sets `deleted_at` instead of removing rows.
    """

    @abstractmethod
    async def create(self, entity: T) -> T:
        """Persist a new entity and return it with generated ID."""
        ...

    @abstractmethod
    async def get_by_id(self, entity_id: UUID) -> T | None:
        """Retrieve a single entity by ID (excludes soft-deleted)."""
        ...

    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> list[T]:
        """Retrieve all entities with pagination (excludes soft-deleted)."""
        ...

    @abstractmethod
    async def update(self, entity_id: UUID, data: dict) -> T | None:
        """Update an entity's fields and return the updated entity."""
        ...

    @abstractmethod
    async def soft_delete(self, entity_id: UUID) -> bool:
        """Mark an entity as deleted (set deleted_at). Returns True if found."""
        ...
