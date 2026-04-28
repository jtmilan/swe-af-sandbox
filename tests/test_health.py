"""Tests for GET /health endpoint — covers AC-1, AC-2, AC-3, AC-4."""

import json


# ---------------------------------------------------------------------------
# AC-1: HTTP 200
# ---------------------------------------------------------------------------

def test_health_status_code(client):
    """GET /health returns 200."""
    response = client.get("/health")
    assert response.status_code == 200


# ---------------------------------------------------------------------------
# AC-2: JSON body {"status": "ok"}
# ---------------------------------------------------------------------------

def test_health_json_body(client):
    """GET /health returns exact JSON body {"status": "ok"}."""
    response = client.get("/health")
    data = json.loads(response.data)
    assert data == {"status": "ok"}


# ---------------------------------------------------------------------------
# AC-3: Content-Type is application/json
# ---------------------------------------------------------------------------

def test_health_content_type(client):
    """GET /health returns Content-Type: application/json."""
    response = client.get("/health")
    assert "application/json" in response.content_type


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

def test_health_post_method_not_allowed(client):
    """POST /health returns 405 — only GET is allowed."""
    response = client.post("/health")
    assert response.status_code == 405


def test_health_put_method_not_allowed(client):
    """PUT /health returns 405 — only GET is allowed."""
    response = client.put("/health")
    assert response.status_code == 405


def test_health_json_key_case(client):
    """JSON key must be lowercase 'status', not 'Status' or 'STATUS'."""
    response = client.get("/health")
    data = json.loads(response.data)
    assert "status" in data
    assert "Status" not in data
    assert "STATUS" not in data


def test_health_json_value(client):
    """JSON value must be 'ok', not 'OK' or 'Ok'."""
    response = client.get("/health")
    data = json.loads(response.data)
    assert data["status"] == "ok"


def test_health_no_extra_keys(client):
    """Response body contains exactly one key."""
    response = client.get("/health")
    data = json.loads(response.data)
    assert len(data) == 1
