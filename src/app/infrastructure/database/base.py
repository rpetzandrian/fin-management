"""SQLAlchemy declarative base with soft-delete mixin."""

import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """SQLAlchemy declarative base class."""

    pass


class SoftDeleteMixin:
    """
    Mixin that adds soft-delete support to any ORM model.

    Instead of deleting rows, sets `deleted_at` timestamp.
    Queries should filter `WHERE deleted_at IS NULL` for active records.
    """

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None,
    )


class TimestampMixin:
    """Mixin that adds created_at and updated_at timestamps."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class BaseSQLModel(Base, TimestampMixin, SoftDeleteMixin):
    """
    Abstract base for all ORM models.

    Provides:
    - UUID primary key
    - created_at / updated_at timestamps
    - soft-delete via deleted_at

    All models should inherit from this instead of Base directly.
    """

    __abstract__ = True

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
