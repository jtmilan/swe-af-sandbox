"""Version endpoint blueprint.

Exposes GET /version returning application name, version, and git commit.
The git commit hash is resolved once at module load and cached for the
lifetime of the process. The VERSION env var is read on every request.
"""

import os
import subprocess

from flask import Blueprint, jsonify


def _resolve_git_commit() -> str:
    """Return the short git commit hash, or 'unknown' if unavailable."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return "unknown"


_COMMIT: str = _resolve_git_commit()

version_bp = Blueprint("version", __name__)


@version_bp.route("/version")
def get_version():
    """Return application version information as JSON."""
    version = os.environ.get("VERSION") or "0.0.0"
    return jsonify(
        name="swe-af-sandbox",
        version=version,
        commit=_COMMIT,
    )
