"""Check the public routing contract independently of router registration."""

import pytest
from fastapi.testclient import TestClient

MODULES = {
    "auth": "auth",
    "users": "users",
    "shops": "shops",
    "products": "products",
    "categories": "categories",
    "cart": "carts",
    "orders": "orders",
    "admin": "admin",
}


@pytest.mark.parametrize("path, module", MODULES.items())
def test_module_route(client: TestClient, path: str, module: str) -> None:
    response = client.get(f"/api/v1/{path}/ping")
    assert response.status_code == 200
    assert response.json() == {"module": module, "status": "ok"}


def test_swagger_and_openapi(client: TestClient) -> None:
    docs = client.get("/docs")
    assert docs.status_code == 200
    assert "swagger-ui" in docs.text
    schema = client.get("/openapi.json")
    assert schema.status_code == 200
    paths = schema.json()["paths"]
    assert "get" in paths["/health"]
    for path in MODULES:
        assert "get" in paths[f"/api/v1/{path}/ping"]


def test_no_unversioned_business_route(client: TestClient) -> None:
    response = client.get("/api/products/ping")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "NOT_FOUND"
