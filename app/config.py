from __future__ import annotations

from pydantic import model_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment (or .env during local dev)."""

    ASYNC_DATABASE_URL: str | None = None
    DBT_PROJECT_PATH: str | None = None

settings = Settings()

