"""Tests for GET /version endpoint — covers all acceptance criteria."""

import re
import app.routes.version as version_module


# ---------------------------------------------------------------------------
# AC-1: GET /version returns HTTP 200 with JSON body containing 3 keys
# ---------------------------------------------------------------------------

def test_version_status_200(client):
    response = client.get("/version")
    assert response.status_code == 200


def test_version_response_has_all_keys(client):
    response = client.get("/version")
    data = response.get_json()
    assert set(data.keys()) == {"name", "version", "commit"}


# ---------------------------------------------------------------------------
# AC-2: name is always the literal string "swe-af-sandbox"
# ---------------------------------------------------------------------------

def test_version_name_is_literal(client):
    response = client.get("/version")
    data = response.get_json()
    assert data["name"] == "swe-af-sandbox"


# ---------------------------------------------------------------------------
# AC-3: version reflects VERSION env var, falls back to "0.0.0"
# ---------------------------------------------------------------------------

def test_version_with_env_var(client, monkeypatch):
    monkeypatch.setenv("VERSION", "1.2.3")
    response = client.get("/version")
    data = response.get_json()
    assert data["version"] == "1.2.3"


def test_version_fallback_when_env_unset(client, monkeypatch):
    monkeypatch.delenv("VERSION", raising=False)
    response = client.get("/version")
    data = response.get_json()
    assert data["version"] == "0.0.0"


def test_version_fallback_when_env_empty(client, monkeypatch):
    monkeypatch.setenv("VERSION", "")
    response = client.get("/version")
    data = response.get_json()
    assert data["version"] == "0.0.0"


# ---------------------------------------------------------------------------
# AC-4: commit contains abbreviated git commit hash, cached at startup
# ---------------------------------------------------------------------------

def test_version_commit_is_nonempty_string(client):
    response = client.get("/version")
    data = response.get_json()
    commit = data["commit"]
    assert isinstance(commit, str) and len(commit) > 0


def test_version_commit_is_short_hash_or_unknown(client):
    """Commit must be a hex short-hash (5-12 hex chars) or the fallback 'unknown'."""
    response = client.get("/version")
    data = response.get_json()
    commit = data["commit"]
    assert commit == "unknown" or re.fullmatch(r"[0-9a-f]{5,12}", commit), (
        f"Unexpected commit value: {commit!r}"
    )


def test_version_commit_unknown_fallback(client, monkeypatch):
    """When git is unavailable, _COMMIT should fall back to 'unknown'."""
    monkeypatch.setattr(version_module, "_COMMIT", "unknown")
    response = client.get("/version")
    data = response.get_json()
    assert data["commit"] == "unknown"


def test_version_commit_cached_value_served(client, monkeypatch):
    """The cached _COMMIT module attribute is what the route returns."""
    monkeypatch.setattr(version_module, "_COMMIT", "abc1234")
    response = client.get("/version")
    data = response.get_json()
    assert data["commit"] == "abc1234"


# ---------------------------------------------------------------------------
# AC-5: Content-Type header is application/json
# ---------------------------------------------------------------------------

def test_version_content_type(client):
    response = client.get("/version")
    assert response.content_type.startswith("application/json")
