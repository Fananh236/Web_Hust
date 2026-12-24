"""Configuration loaded when a FastAPI application is created."""

from typing import Annotated, Literal

from pydantic import AfterValidator, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.core.security import validate_origin

Origin = Annotated[str, AfterValidator(validate_origin)]


class Settings(BaseSettings):
    """Environment variables override values in the local backend/.env."""

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "Shopee Clone API"
    app_env: Literal["development", "test", "production"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    database_url: SecretStr | None = None
    cors_origins: list[Origin] | None = None

    @property
    def allowed_origins(self) -> list[str]:
        """Only development gets a default Vue origin. An explicit [] disables it."""
        if self.cors_origins is not None:
            return self.cors_origins
        return ["http://localhost:5173"] if self.app_env == "development" else []
