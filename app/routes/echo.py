"""Echo endpoint."""

from flask import Blueprint, jsonify, request

echo_bp = Blueprint("echo", __name__)


@echo_bp.route("/echo", methods=["GET"])
def echo():
    """Return the submitted message and its length.

    Query params:
        msg   – required, non-empty, max 200 characters.
        upper – optional, set to "true" to uppercase the message.

    Returns JSON ``{"msg": <str>, "length": <int>}`` on success.
    """
    msg = request.args.get("msg")

    if msg is None:
        return jsonify({"error": "msg required"}), 400

    if msg == "":
        return jsonify({"error": "msg cannot be empty"}), 400

    if len(msg) > 200:
        return jsonify({"error": "msg too long"}), 413

    if request.args.get("upper") == "true":
        msg = msg.upper()

    return jsonify({"msg": msg, "length": len(msg)}), 200
