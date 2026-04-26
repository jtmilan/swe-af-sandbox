from app import app


def test_health_returns_200():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_json_status_ok():
    client = app.test_client()
    response = client.get("/health")
    assert response.json == {"status": "ok"}
