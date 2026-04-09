"""Transaction DTOs — request/response schemas for transaction endpoints."""

from datetime import date

from pydantic import BaseModel, Field, field_validator

from app.domain.entities.transaction import CategoryEnum


class TransactionCreateRequest(BaseModel):
    """Create transaction request payload.

    Validates business rules BR-01, BR-02, BR-03.
    """

    transaction_date: date
    category: CategoryEnum
    amount: float = Field(..., gt=0, description="Must be positive (BR-03)")
    note: str = Field(default="", max_length=500)

    @field_validator("transaction_date")
    @classmethod
    def date_not_in_future(cls, v: date) -> date:
        """BR-01: transaction_date must not be greater than today."""
        if v > date.today():
            raise ValueError("Tanggal tidak boleh lebih besar dari hari ini")
        return v


class TransactionUpdateRequest(BaseModel):
    """Update transaction request payload."""

    transaction_date: date | None = None
    category: CategoryEnum | None = None
    amount: float | None = Field(default=None, gt=0)
    note: str | None = None

    @field_validator("transaction_date")
    @classmethod
    def date_not_in_future(cls, v: date | None) -> date | None:
        if v is not None and v > date.today():
            raise ValueError("Tanggal tidak boleh lebih besar dari hari ini")
        return v


class TransactionResponse(BaseModel):
    """Transaction response payload."""

    id: str
    transaction_date: date
    category: CategoryEnum
    amount: float
    note: str
    user_id: str
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
