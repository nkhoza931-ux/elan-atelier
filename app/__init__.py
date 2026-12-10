from flask import Flask


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    @app.route("/")
    def home():
        return "ÉLAN Atelier: Flask is running."

    return app