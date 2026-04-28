"""Health check endpoint."""

from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.route("/health", methods=["GET"])
def health():
    """Return service health status.

    Returns HTTP 200 with JSON body {"status": "ok"}.
    """
    return jsonify({"status": "ok"}), 200
