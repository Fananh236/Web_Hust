"""Shared API test fixtures."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test defaults independently of the developer's shell configuration."""
    for field in Settings.model_fields:
        monkeypatch.delenv(field.upper(), raising=False)


@pytest.fixture
def client() -> Iterator[TestClient]:
    """Use the context manager to execute the full FastAPI lifespan."""
    with TestClient(create_app(Settings(_env_file=None))) as test_client:
        yield test_client
