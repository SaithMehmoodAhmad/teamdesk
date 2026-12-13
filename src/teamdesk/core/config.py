
from functools import lru_cache
from typing import Literal

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "TeamDesk API"
    environment: Literal["local", "test", "staging", "production"] = "local"
    debug: bool = False

    database_url: str = "postgresql+asyncpg://teamdesk:teamdesk@localhost:5432/teamdesk"
    redis_url: str = "redis://localhost:6379/0"

    jwt_secret: SecretStr = SecretStr("dev-only-change-me")
    access_token_minutes: int = 15

    cors_origins: list[str] = ["http://localhost:3000"]

    @property
    def is_production(self) -> bool:
        return self.environment == "production"

    # Production security validation
    @model_validator(mode="after")
    def check_production_safety(self) -> "Settings": #noqa
        if self.environment == "production":
            if self.jwt_secret.get_secret_value() == "dev-only-change-me":
                raise ValueError("JWT_SECRET must be set in production")

            if self.debug:
                raise ValueError("DEBUG must be false in production")

        return self


@lru_cache
def get_settings() -> Settings:
    """Built once, then cached. Override in tests with dependency_overrides."""
    return Settings()
