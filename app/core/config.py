"""Application configuration loaded from environment / defaults."""
from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"


class Settings(BaseSettings):
    """Runtime settings for the API."""

    app_name: str = "FastAPI User & Files API"
    database_url: str = f"sqlite:///{BASE_DIR / 'app.db'}"
    upload_dir: Path = UPLOAD_DIR
    max_upload_mb: int = 10
    allowed_extensions: set[str] = {
        ".txt", ".pdf", ".png", ".jpg", ".jpeg", ".gif",
        ".csv", ".docx", ".xlsx", ".zip",
    }

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
settings.upload_dir.mkdir(exist_ok=True)
