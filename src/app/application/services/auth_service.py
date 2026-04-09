"""Authentication service — password hashing and session management."""

import bcrypt


class AuthService:
    """
    Handles authentication logic:
    - Password hashing and verification (bcrypt)

    In monolith mode, session management is handled by Streamlit's
    st.session_state — no JWT tokens needed.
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
