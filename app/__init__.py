"""Flask application factory."""

from flask import Flask


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)

    from app.routes.version import version_bp

    app.register_blueprint(version_bp)

    return app
