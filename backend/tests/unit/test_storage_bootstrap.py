from unittest.mock import Mock

import pytest
from botocore.exceptions import ClientError

from app.services.storage import bootstrap


def error(code: str) -> ClientError:
    return ClientError({"Error": {"Code": code}}, "HeadBucket")


def test_existing_bucket_not_recreated(monkeypatch: pytest.MonkeyPatch) -> None:
    client = Mock()
    monkeypatch.setattr(bootstrap, "create_storage_client", lambda: client)
    bootstrap.ensure_bucket()
    client.head_bucket.assert_called_once_with(Bucket=bootstrap.settings.S3_BUCKET_NAME)
    client.create_bucket.assert_not_called()


def test_missing_bucket_created(monkeypatch: pytest.MonkeyPatch) -> None:
    client = Mock()
    client.head_bucket.side_effect = error("404")
    monkeypatch.setattr(bootstrap, "create_storage_client", lambda: client)
    monkeypatch.setattr(bootstrap.settings, "S3_REGION", "us-east-1")
    bootstrap.ensure_bucket()
    client.create_bucket.assert_called_once_with(Bucket=bootstrap.settings.S3_BUCKET_NAME)


def test_forbidden_bucket_not_recreated(monkeypatch: pytest.MonkeyPatch) -> None:
    client = Mock()
    client.head_bucket.side_effect = error("403")
    monkeypatch.setattr(bootstrap, "create_storage_client", lambda: client)
    with pytest.raises(ClientError):
        bootstrap.ensure_bucket()
    client.create_bucket.assert_not_called()
