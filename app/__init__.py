"""Flask application factory.

Wires the smoke blueprint into a fresh Flask app. Intentionally
free of conditional logic so cyclomatic complexity stays at 1.
"""

from flask import Flask

from app.routes.smoke import smoke_bp


def create_app() -> Flask:
    """Build and return a configured Flask application instance."""
    application = Flask(__name__)
    application.register_blueprint(smoke_bp)
    return application
