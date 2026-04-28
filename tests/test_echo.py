"""Tests for GET /echo endpoint — covers AC-1 through AC-6 + edge cases."""

import json


# ---------------------------------------------------------------------------
# AC-1: Missing msg → 400 {"error": "msg required"}
# ---------------------------------------------------------------------------

def test_echo_missing_msg(client):
    """GET /echo with no msg param returns 400 and error body."""
    response = client.get("/echo")
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data == {"error": "msg required"}


# ---------------------------------------------------------------------------
# AC-2: Empty msg → 400 {"error": "msg cannot be empty"}
# ---------------------------------------------------------------------------

def test_echo_empty_msg(client):
    """GET /echo?msg= returns 400 and error body."""
    response = client.get("/echo?msg=")
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data == {"error": "msg cannot be empty"}


# ---------------------------------------------------------------------------
# AC-3: msg > 200 chars → 413 {"error": "msg too long"}
# ---------------------------------------------------------------------------

def test_echo_too_long(client):
    """GET /echo?msg=<201 chars> returns 413 and error body."""
    response = client.get("/echo?msg=" + "x" * 201)
    assert response.status_code == 413
    data = json.loads(response.data)
    assert data == {"error": "msg too long"}


# ---------------------------------------------------------------------------
# AC-4: Valid echo → 200 {"msg": <val>, "length": <int>}
# ---------------------------------------------------------------------------

def test_echo_success(client):
    """GET /echo?msg=hello returns 200 with msg and length."""
    response = client.get("/echo?msg=hello")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data == {"msg": "hello", "length": 5}


# ---------------------------------------------------------------------------
# AC-5: upper=true uppercases the message
# ---------------------------------------------------------------------------

def test_echo_upper(client):
    """GET /echo?msg=hello&upper=true returns uppercased msg, same length."""
    response = client.get("/echo?msg=hello&upper=true")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data == {"msg": "HELLO", "length": 5}


# ---------------------------------------------------------------------------
# Edge cases — Failure Mode #3: boundary at exactly 200 chars
# ---------------------------------------------------------------------------

def test_echo_boundary_200_chars_allowed(client):
    """Exactly 200-char msg is within limit → 200."""
    response = client.get("/echo?msg=" + "a" * 200)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["length"] == 200


def test_echo_boundary_201_chars_rejected(client):
    """Exactly 201-char msg exceeds limit → 413."""
    response = client.get("/echo?msg=" + "a" * 201)
    assert response.status_code == 413


# ---------------------------------------------------------------------------
# Edge cases — Failure Mode #5: Content-Type must be application/json
# ---------------------------------------------------------------------------

def test_echo_success_content_type(client):
    """GET /echo?msg=hello returns Content-Type: application/json."""
    response = client.get("/echo?msg=hello")
    assert "application/json" in response.content_type


# ---------------------------------------------------------------------------
# Edge cases — Failure Mode #4 / #6: upper param strict comparison
# ---------------------------------------------------------------------------

def test_echo_upper_false_not_uppercased(client):
    """upper=false does not uppercase the message (non-'true' value)."""
    response = client.get("/echo?msg=hello&upper=false")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["msg"] == "hello"


def test_echo_upper_TRUE_not_uppercased(client):
    """upper=TRUE (uppercase) does not trigger uppercasing — strict match only."""
    response = client.get("/echo?msg=hello&upper=TRUE")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["msg"] == "hello"


def test_echo_upper_absent_not_uppercased(client):
    """No upper param → message is not uppercased."""
    response = client.get("/echo?msg=world")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["msg"] == "world"


# ---------------------------------------------------------------------------
# Edge cases — method not allowed
# ---------------------------------------------------------------------------

def test_echo_post_method_not_allowed(client):
    """POST /echo returns 405 — only GET is defined."""
    response = client.post("/echo")
    assert response.status_code == 405
