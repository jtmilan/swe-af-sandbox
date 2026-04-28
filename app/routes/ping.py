"""Blueprint for the /ping health-check endpoint."""

import time

from flask import Blueprint, jsonify

ping_bp = Blueprint("ping", __name__)


@ping_bp.route("/ping", methods=["GET"])
def ping():
    """Return a JSON health-check response with the current epoch timestamp."""
    return jsonify(pong=True, timestamp=int(time.time())), 200
