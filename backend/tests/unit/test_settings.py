from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError
from sqlalchemy.engine import make_url

from app.core.config import Settings


def build_settings(**overrides: Any) -> Settings:
    return Settings(_env_file=None, **overrides)


def test_defaults_do_not_require_ai_credentials() -> None:
    cfg = build_settings()
    assert cfg.AI_PROVIDER == "gemini"
    assert cfg.GEMINI_API_KEY is None
    assert make_url(cfg.DATABASE_URL).drivername == "postgresql+asyncpg"
    assert make_url(cfg.DATABASE_URL).host == "localhost"
    assert "*" not in cfg.BACKEND_CORS_ORIGINS


def test_derive_database_url_with_special_character_password() -> None:
    cfg = build_settings(
        POSTGRES_SERVER="postgres",
        POSTGRES_PORT=5433,
        POSTGRES_PASSWORD="pa:ss@word/123",
        POSTGRES_DB="stories",
    )
    url = make_url(cfg.DATABASE_URL)
    assert url.host == "postgres"
    assert url.port == 5433
    assert url.password == "pa:ss@word/123"
    assert url.database == "stories"
    assert "pa:ss@word/123" not in repr(cfg)


def test_explicit_database_and_redis_urls_take_precedence() -> None:
    url = "postgresql+asyncpg://user:password@db:5432/stories"
    cfg = build_settings(
        DATABASE_URL=url,
        POSTGRES_SERVER="other-db",
        REDIS_HOST="redis",
        REDIS_PORT=6380,
        CELERY_RESULT_BACKEND="redis://results:6379/2",
    )
    assert cfg.DATABASE_URL == url
    assert cfg.CELERY_BROKER_URL == "redis://redis:6380/0"
    assert cfg.CELERY_RESULT_BACKEND == "redis://results:6379/2"


def test_rejects_sync_database_driver() -> None:
    with pytest.raises(ValidationError, match="must use postgresql\\+asyncpg"):
        build_settings(DATABASE_URL="postgresql://user:pass@db/stories")


def test_rejects_invalid_database_url() -> None:
    with pytest.raises(ValidationError, match="not a valid database URL"):
        build_settings(DATABASE_URL="invalid-url")


def test_rejects_wildcard_cors() -> None:
    with pytest.raises(ValidationError, match="Wildcard CORS"):
        build_settings(BACKEND_CORS_ORIGINS=["*"])


def test_production_requires_secret_and_explicit_credentials() -> None:
    with pytest.raises(ValidationError, match="DEBUG must be disabled"):
        build_settings(ENVIRONMENT="production")
    with pytest.raises(ValidationError, match="secure SECRET_KEY"):
        build_settings(ENVIRONMENT="production", DEBUG=False)
    with pytest.raises(ValidationError, match="database credentials"):
        build_settings(ENVIRONMENT="production", DEBUG=False, SECRET_KEY="x" * 40)
    with pytest.raises(ValidationError, match="object storage credentials"):
        build_settings(
            ENVIRONMENT="production",
            DEBUG=False,
            SECRET_KEY="x" * 40,
            POSTGRES_PASSWORD="test-only-db-password",
        )
    cfg = build_settings(
        ENVIRONMENT="production",
        DEBUG=False,
        SECRET_KEY="x" * 40,
        POSTGRES_PASSWORD="test-only-db-password",
        S3_ACCESS_KEY="test-only-access",
        S3_SECRET_KEY="test-only-storage-password",
    )
    assert cfg.ENVIRONMENT == "production"
    assert "test-only-storage-password" not in repr(cfg)


def test_masks_ai_key() -> None:
    cfg = build_settings(GEMINI_API_KEY="test-only-not-a-real-key")
    assert cfg.GEMINI_API_KEY.get_secret_value() == "test-only-not-a-real-key"
    assert "test-only-not-a-real-key" not in repr(cfg)


@pytest.mark.parametrize(
    ("relative_path", "host", "redis_host"),
    [("backend/.env.example", "localhost", "localhost"), ("docker/.env.example", "postgres", "redis")],
)
def test_environment_examples(relative_path: str, host: str, redis_host: str) -> None:
    root = Path(__file__).resolve().parents[3]
    cfg = Settings(_env_file=root / relative_path)
    assert make_url(cfg.DATABASE_URL).host == host
    assert cfg.CELERY_BROKER_URL == f"redis://{redis_host}:6379/0"
    assert cfg.GEMINI_API_KEY is None
