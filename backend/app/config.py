from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

AVAILABLE_MODELS = [
    "gemini-3-flash-preview",
    "gemini-3.1-pro-preview",
    "gemini-3.1-flash-lite-preview"
]

DEFAULT_MODEL = "gemini-3-flash-preview"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Gemini AI
    gemini_api_key: str = ""
    gemini_model_name: str = DEFAULT_MODEL

    # Database
    database_url: str = "sqlite:///./data/invoices.db"

    # Upload
    upload_dir: str = "uploads"
    max_upload_size_mb: int = 20

    # App
    app_title: str = "Invoice & Receipt AI Processor"
    app_version: str = "1.0.0"
    cors_origins: list[str] = ["http://localhost:3000", "http://frontend:3000"]


@lru_cache
def get_settings() -> Settings:
    return Settings()
