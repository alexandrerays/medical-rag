from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_unknown_route_returns_404():
    response = client.get("/unknown-route")

    assert response.status_code == 404


def test_health_rejects_post_with_405():
    response = client.post("/health")

    assert response.status_code == 405


def test_ask_without_question_returns_422():
    response = client.post("/ask", json={})

    assert response.status_code == 422
