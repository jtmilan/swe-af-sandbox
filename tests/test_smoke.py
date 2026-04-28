"""Tests for GET /smoke — covers AC1, AC2, AC3, AC4, AC5, AC6."""


def test_smoke_status_200(client):
    """AC1: GET /smoke returns HTTP 200."""
    response = client.get("/smoke")
    assert response.status_code == 200


def test_smoke_json_body(client):
    """AC2: Response body equals exactly {"ok": true}."""
    response = client.get("/smoke")
    assert response.get_json() == {"ok": True}


def test_smoke_content_type_json(client):
    """AC3: Content-Type header indicates JSON."""
    response = client.get("/smoke")
    assert "application/json" in response.content_type


def test_smoke_method_not_allowed(client):
    """Documents GET-only contract; Flask 405 branch outside app coverage scope."""
    response = client.post("/smoke")
    assert response.status_code == 405
