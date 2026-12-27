from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app


def test_health_and_openapi() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {
            "status": "healthy",
            "project": settings.PROJECT_NAME,
            "environment": settings.ENVIRONMENT,
        }
        schema = client.get(f"{settings.API_V1_STR}/openapi.json").json()
        assert "/health" in schema["paths"]
        assert "HealthResponse" in schema["components"]["schemas"]


def test_unapproved_cors_origin_has_no_access_header() -> None:
    with TestClient(app) as client:
        response = client.get("/health", headers={"Origin": "https://unknown.invalid"})
        assert response.status_code == 200
        assert "access-control-allow-origin" not in response.headers
