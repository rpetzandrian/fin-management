"""Transaction ORM model — maps to the 'transactions' table."""

import uuid
from datetime import date

from sqlalchemy import Date, Float, ForeignKey, String
from sqlalchemy import Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.entities.transaction import CategoryEnum
from app.infrastructure.database.base import BaseSQLModel


class TransactionModel(BaseSQLModel):
    """
    SQLAlchemy model for the transactions table.

    Business rules enforced at DB level:
    - category is an enum (IN/OUT) — BR-02
    - amount stored as float — application layer validates > 0 (BR-03)
    - transaction_date is required — BR-01
    """

    __tablename__ = "transactions"

    transaction_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    category: Mapped[CategoryEnum] = mapped_column(
        SAEnum(CategoryEnum, name="category_enum", create_constraint=True),
        nullable=False,
    )
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str] = mapped_column(String(500), default="")
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )
