"""Flask application factory."""

from flask import Flask

from app.routes.ping import ping_bp


def create_app():
    """Create and configure the Flask application."""
    application = Flask(__name__)
    application.register_blueprint(ping_bp)
    return application
