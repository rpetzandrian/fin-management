"""Base entity — shared fields for all domain entities."""

from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4


@dataclass
class BaseEntity:
    """
    Base entity with common fields.

    All domain entities inherit from this class to get:
    - UUID primary key
    - Timestamp tracking (created_at, updated_at)
    - Soft delete support (deleted_at)
    """

    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    deleted_at: datetime | None = field(default=None)

    @property
    def is_deleted(self) -> bool:
        return self.deleted_at is not None
