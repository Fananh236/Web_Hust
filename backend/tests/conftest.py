"""Shared API test fixtures."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client() -> Iterator[TestClient]:
    """Use the context manager to execute the full FastAPI lifespan."""
    with TestClient(create_app()) as test_client:
        yield test_client
