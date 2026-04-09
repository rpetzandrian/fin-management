"""Application settings — loaded from environment variables / .env file."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Central configuration for the application.

    Values are loaded from environment variables or a .env file.
    See .env.example for all available settings.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",  # Silently ignore env vars not declared as fields (e.g. POSTGRES_* used by Docker)
    )

    # --- App ---
    app_name: str = "fin-management"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = True

    # --- Database ---
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/fin_management"

    # --- JWT Auth ---
    secret_key: str = "change-me-to-a-random-secret-key"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # --- Frontend ---
    api_base_url: str = "http://localhost:8000"

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


# Singleton settings instance — import this everywhere
settings = Settings()
