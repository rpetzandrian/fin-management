"""Authentication service — JWT token management and password hashing."""

from datetime import UTC, datetime, timedelta

import bcrypt
import jwt

from app.config import settings


class AuthService:
    """
    Handles authentication logic:
    - Password hashing and verification (bcrypt)
    - JWT token creation and validation

    This is a pure application service — no database dependency.
    It works with any repository that provides User entities.
    """

    @staticmethod
    def hash_password(password: str) -> str:
        """Hash a plain-text password using bcrypt."""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Verify a plain-text password against a bcrypt hash."""
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )

    @staticmethod
    def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
        """
        Create a JWT access token.

        Args:
            data: Payload to encode (must include 'sub' for user identifier).
            expires_delta: Custom expiration time. Defaults to settings value.

        Returns:
            Encoded JWT string.
        """
        to_encode = data.copy()
        expire = datetime.now(UTC) + (
            expires_delta or timedelta(minutes=settings.access_token_expire_minutes)
        )
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, settings.secret_key, algorithm=settings.jwt_algorithm)

    @staticmethod
    def decode_access_token(token: str) -> dict:
        """
        Decode and validate a JWT access token.

        Raises:
            jwt.ExpiredSignatureError: If token has expired.
            jwt.InvalidTokenError: If token is malformed.
        """
        return jwt.decode(token, settings.secret_key, algorithms=[settings.jwt_algorithm])
