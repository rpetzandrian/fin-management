"""User domain entity."""

from dataclasses import dataclass, field

from app.domain.entities.base import BaseEntity


@dataclass
class User(BaseEntity):
    """
    User entity representing an admin of the system.

    Attributes:
        username: Unique login identifier.
        email: User email address.
        full_name: Display name.
        hashed_password: Bcrypt-hashed password (never store plain text).
        is_active: Whether the account is enabled.
    """

    username: str = ""
    email: str = ""
    full_name: str = ""
    hashed_password: str = ""
    is_active: bool = field(default=True)
