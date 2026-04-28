"""Flask application factory."""

from flask import Flask


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)

    from app.routes.health import health_bp
    from app.routes.echo import echo_bp

    app.register_blueprint(health_bp)
    app.register_blueprint(echo_bp)

    return app
