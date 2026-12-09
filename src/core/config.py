
from functools import lru_cache
from pathlib import Path

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Nexora"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    DATABASE_URL: str

    UPLOAD_DIR: Path = Path("storage/uploads")
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024

    ALLOWED_EXTENSIONS: set[str] = {".pdf", ".docx", ".txt"}

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @model_validator(mode="after")
    def validate_settings(self):
        if self.ENVIRONMENT == "production" and self.DEBUG:
            raise ValueError("DEBUG must be False in production.")

        if self.MAX_UPLOAD_SIZE <= 0:
            raise ValueError("MAX_UPLOAD_SIZE must be positive.")

        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
