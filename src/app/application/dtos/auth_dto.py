"""Authentication DTOs — request/response schemas for auth endpoints."""

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """Login request payload."""

    username: str = Field(..., min_length=3, max_length=50, examples=["admin"])
    password: str = Field(..., min_length=6, examples=["secret123"])


class TokenResponse(BaseModel):
    """JWT token response."""

    access_token: str
    token_type: str = "bearer"


class RegisterRequest(BaseModel):
    """User registration request payload."""

    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., examples=["admin@rental.com"])
    full_name: str = Field(..., min_length=1, max_length=100)
    password: str = Field(..., min_length=6)


class UserResponse(BaseModel):
    """Public user data (excludes password)."""

    id: str
    username: str
    email: str
    full_name: str
    is_active: bool

    class Config:
        from_attributes = True
