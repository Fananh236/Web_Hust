"""Exercise application settings, lifecycle, browser access and error handling."""

import logging

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.core.config import Settings
from app.main import create_app


def test_lifespan_and_environment(monkeypatch, caplog) -> None:
    monkeypatch.setenv("APP_NAME", "Test Shop")
    monkeypatch.setenv("APP_ENV", "production")
    settings = Settings(_env_file=None)
    assert settings.database_url is None
    assert settings.allowed_origins == []
    with caplog.at_level(logging.INFO, logger="app"):
        with TestClient(create_app(settings)) as client:
            assert "Starting Test Shop" in caplog.messages
            assert client.get("/health").status_code == 200
        assert "Stopped Test Shop" in caplog.messages


def test_explicit_origins_from_env(monkeypatch) -> None:
    monkeypatch.setenv("CORS_ORIGINS", '["https://shop.example/"]')
    settings = Settings(_env_file=None, app_env="production")
    assert settings.allowed_origins == ["https://shop.example"]


@pytest.mark.parametrize("origin", ["*", "https://*.example", "https://shop.example/api"])
def test_invalid_origin_rejected(origin: str) -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, cors_origins=[origin])


@pytest.mark.parametrize(
    "origin, expected_status",
    [("http://localhost:5173", 200), ("https://unknown.example", 400)],
)
def test_cors_preflight(client: TestClient, origin: str, expected_status: int) -> None:
    response = client.options(
        "/health",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Authorization, Content-Type",
        },
    )
    assert response.status_code == expected_status
    expected_origin = origin if expected_status == 200 else None
    assert response.headers.get("access-control-allow-origin") == expected_origin


def test_method_error_preserves_allow_header(client: TestClient) -> None:
    response = client.post("/health")
    assert response.status_code == 405
    assert "GET" in response.headers["allow"]
    assert response.json()["error"]["code"] == "METHOD_NOT_ALLOWED"


def test_errors_hide_request_and_exception_details() -> None:
    app = create_app(Settings(_env_file=None))

    @app.get("/test-error")
    async def fail(value: int) -> None:
        raise RuntimeError("sensitive detail")

    with TestClient(app, raise_server_exceptions=False) as client:
        invalid = client.get("/test-error?value=private")
        assert invalid.status_code == 422
        assert "private" not in invalid.text
        failure = client.get("/test-error?value=1")
        assert failure.status_code == 500
        assert failure.json()["error"]["code"] == "INTERNAL_ERROR"
        assert "sensitive detail" not in failure.text
