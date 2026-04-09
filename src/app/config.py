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
        extra="ignore",
    )

    # --- App ---
    app_name: str = "fin-management"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = True

    # --- Database (sync) ---
    database_url: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/fin_management"

    # --- Auth ---
    secret_key: str = "change-me-to-a-random-secret-key"
    session_timeout_minutes: int = 30

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


# Singleton settings instance
settings = Settings()
