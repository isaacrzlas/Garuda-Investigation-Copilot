from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Garuda"
    app_version: str = "0.1.0"
    environment: str = Field(default="development", validation_alias="APP_ENV")
    api_prefix: str = "/api/v1"
    database_url: str = Field(
        default="postgresql+psycopg://garuda:garuda@localhost:5432/garuda",
        validation_alias="DATABASE_URL",
    )
    frontend_origin: str = Field(default="http://localhost:5173", validation_alias="FRONTEND_ORIGIN")
    gemini_api_key: str | None = Field(default=None, validation_alias="GEMINI_API_KEY")
    gemini_model: str = Field(default="gemini-2.5-flash", validation_alias="GEMINI_MODEL")
    jwt_secret: str = Field(default="change-this-local-development-secret", validation_alias="JWT_SECRET")
    access_token_minutes: int = Field(default=480, validation_alias="ACCESS_TOKEN_MINUTES")
    rate_limit_per_minute: int = Field(default=120, validation_alias="RATE_LIMIT_PER_MINUTE")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
