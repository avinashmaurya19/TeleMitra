from typing import Literal, Self

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL, make_url
from sqlalchemy.exc import ArgumentError


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
        hide_input_in_errors=True,
    )

    ENVIRONMENT: Literal["development", "test", "staging", "production"] = "development"
    DEBUG: bool = True
    PROJECT_NAME: str = "TaleMitra API"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: SecretStr | None = None
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=10080, gt=0)

    BACKEND_CORS_ORIGINS: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://localhost:8000",
            "http://localhost:8080",
        ]
    )

    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: int = Field(default=5432, ge=1, le=65535)
    POSTGRES_USER: str = "talemitra"
    POSTGRES_PASSWORD: str = Field(default="talemitra_secret", repr=False)
    POSTGRES_DB: str = "talemitra_db"
    DATABASE_URL: str = Field(default="", repr=False)

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = Field(default=6379, ge=1, le=65535)
    CELERY_BROKER_URL: str = Field(default="", repr=False)
    CELERY_RESULT_BACKEND: str = Field(default="", repr=False)

    S3_ENDPOINT_URL: str | None = "http://localhost:9000"
    S3_ACCESS_KEY: str = "minioadmin"
    S3_SECRET_KEY: str = Field(default="minioadmin123", repr=False)
    S3_BUCKET_NAME: str = "talemitra-media"
    S3_REGION: str = "us-east-1"

    AI_PROVIDER: Literal["gemini"] = "gemini"
    GEMINI_API_KEY: SecretStr | None = None
    GEMINI_MODEL: str | None = None

    TTS_PROVIDER: str = "elevenlabs"
    ELEVENLABS_API_KEY: SecretStr | None = None
    AZURE_SPEECH_KEY: SecretStr | None = None
    AZURE_SPEECH_REGION: str = "eastus"

    @model_validator(mode="after")
    def resolve_and_validate(self) -> Self:
        if not self.DATABASE_URL:
            self.DATABASE_URL = URL.create(
                "postgresql+asyncpg",
                username=self.POSTGRES_USER,
                password=self.POSTGRES_PASSWORD,
                host=self.POSTGRES_SERVER,
                port=self.POSTGRES_PORT,
                database=self.POSTGRES_DB,
            ).render_as_string(hide_password=False)
        try:
            database = make_url(self.DATABASE_URL)
        except ArgumentError:
            raise ValueError("DATABASE_URL is not a valid database URL") from None
        if database.drivername != "postgresql+asyncpg":
            raise ValueError("DATABASE_URL must use postgresql+asyncpg")

        redis_url = f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"
        self.CELERY_BROKER_URL = self.CELERY_BROKER_URL or redis_url
        self.CELERY_RESULT_BACKEND = self.CELERY_RESULT_BACKEND or redis_url

        if any(origin.strip() == "*" for origin in self.BACKEND_CORS_ORIGINS):
            raise ValueError("Wildcard CORS origins are not allowed with credentials")

        if self.ENVIRONMENT == "production":
            self._validate_production(database)
        return self

    def _validate_production(self, database: URL) -> None:
        if self.DEBUG:
            raise ValueError("DEBUG must be disabled in production")
        secret = self.SECRET_KEY.get_secret_value() if self.SECRET_KEY else ""
        if (
            len(secret) < 32
            or "replace" in secret.lower()
            or "change-in" in secret.lower()
        ):
            raise ValueError("Set a secure SECRET_KEY in the production environment")
        if not database.password or database.password == "talemitra_secret":
            raise ValueError("Set non-default database credentials in production")
        if (
            not self.S3_ACCESS_KEY
            or not self.S3_SECRET_KEY
            or self.S3_ACCESS_KEY == "minioadmin"
            or self.S3_SECRET_KEY == "minioadmin123"
        ):
            raise ValueError("Set non-default object storage credentials in production")


settings = Settings()
