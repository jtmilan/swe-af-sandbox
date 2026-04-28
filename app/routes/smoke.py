"""Smoke endpoint.

Exposes ``GET /smoke`` returning ``{"ok": true}`` as JSON. Deliberately
branch-free: a single linear handler keeps cyclomatic complexity at 1
and makes 100% line+branch coverage trivial.
"""

from flask import Blueprint, jsonify
from flask.wrappers import Response

smoke_bp = Blueprint("smoke", __name__)


@smoke_bp.get("/smoke")
def smoke() -> Response:
    """Return a static success payload for liveness probes."""
    return jsonify({"ok": True})
