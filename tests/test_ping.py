"""Tests for the /ping health-check endpoint — covers AC-1 through AC-5."""

import time

import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


# AC-1: GET /ping returns 200
def test_ping_status_code(client):
    response = client.get("/ping")
    assert response.status_code == 200


# AC-3: Content-Type is application/json
def test_ping_content_type(client):
    response = client.get("/ping")
    assert response.content_type.startswith("application/json")


# AC-2: body has pong=true and timestamp is an integer
def test_ping_body_shape(client):
    before = int(time.time())
    response = client.get("/ping")
    after = int(time.time()) + 1
    data = response.get_json()

    assert data["pong"] is True
    assert isinstance(data["timestamp"], int)
    assert before <= data["timestamp"] <= after


# AC-2 edge case: timestamp is not a float
def test_ping_timestamp_is_not_float(client):
    data = client.get("/ping").get_json()
    assert not isinstance(data["timestamp"], float)


# AC-2 edge case: response body contains exactly the two expected keys
def test_ping_body_exact_keys(client):
    data = client.get("/ping").get_json()
    assert set(data.keys()) == {"pong", "timestamp"}


# AC-4: Blueprint wiring — wrong method returns 405
def test_ping_post_not_allowed(client):
    response = client.post("/ping")
    assert response.status_code == 405


# AC-4: Blueprint wiring — endpoint not found for wrong path
def test_ping_wrong_path_returns_404(client):
    response = client.get("/pong")
    assert response.status_code == 404
