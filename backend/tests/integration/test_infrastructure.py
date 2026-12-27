"""Opt-in smoke tests against the local development infrastructure."""

import asyncio
import os

import pytest

pytestmark = [
    pytest.mark.infrastructure,
    pytest.mark.skipif(
        os.getenv("TALEMITRA_RUN_INFRA_TESTS") != "1",
        reason="Set TALEMITRA_RUN_INFRA_TESTS=1 with local services running",
    ),
]


def test_postgresql_connectivity() -> None:
    from sqlalchemy import literal, select

    from app.db.session import engine

    async def check_database() -> None:
        try:
            async with engine.connect() as connection:
                assert (await connection.execute(select(literal(1)))).scalar_one() == 1
        finally:
            await engine.dispose()

    asyncio.run(check_database())


def test_redis_connectivity() -> None:
    from redis import Redis

    from app.core.config import settings

    with Redis.from_url(settings.CELERY_BROKER_URL, socket_timeout=3) as client:
        assert client.ping()


def test_media_bucket_exists() -> None:
    from app.services.storage.bootstrap import create_storage_client, settings

    client = create_storage_client()
    response = client.head_bucket(Bucket=settings.S3_BUCKET_NAME)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200


def test_worker_returns_result() -> None:
    from app.workers.celery_app import celery_app

    result = celery_app.send_task("talemitra.smoke.ping")
    assert result.get(timeout=15) == {"status": "ok"}
