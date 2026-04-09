"""Transaction domain entity."""

from dataclasses import dataclass, field
from datetime import date
from enum import Enum

from app.domain.entities.base import BaseEntity


class CategoryEnum(str, Enum):
    """Transaction category — income (IN) or expense (OUT)."""

    IN = "in"
    OUT = "out"


@dataclass
class Transaction(BaseEntity):
    """
    Transaction entity for recording income/expense.

    Business Rules:
    - BR-01: transaction_date must be valid (YYYY-MM-DD, not empty).
    - BR-02: category must be IN or OUT.
    - BR-03: amount must be positive, non-zero.
    - BR-06: Profit = Total IN - Total OUT (calculated, not stored).
    - BR-08: Soft delete for audit trail.

    Attributes:
        transaction_date: Date of the transaction.
        category: Income (IN) or Expense (OUT).
        amount: Transaction value (must be > 0).
        note: Optional description/remark.
        user_id: FK to the admin who created this transaction.
    """

    transaction_date: date = field(default_factory=date.today)
    category: CategoryEnum = CategoryEnum.IN
    amount: float = 0.0
    note: str = ""
    user_id: str = ""
