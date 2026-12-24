"""Public application liveness checks."""

from fastapi.testclient import TestClient


def test_health_without_credentials_or_database(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
