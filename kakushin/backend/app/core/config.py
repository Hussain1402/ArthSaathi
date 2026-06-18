"""ArthSaathi Backend — Configuration."""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database — defaults to local SQLite for dev (no Postgres needed)
    database_url: str = "sqlite+aiosqlite:///./arthsaathi.db"

    # Auth
    jwt_secret: str = "dev-secret-change-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expiry_minutes: int = 1440  # 24 hours

    # External APIs (all optional for local dev)
    anthropic_api_key: str = ""
    sarvam_api_key: str = ""
    elevenlabs_api_key: str = ""
    google_cloud_credentials: str = ""

    # App
    app_name: str = "ArthSaathi"
    debug: bool = True

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Cached settings instance."""
    return Settings()
