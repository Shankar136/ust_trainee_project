"""Flask application factory."""

from flask import Flask


def create_app(config_object=None) -> Flask:
    app = Flask(__name__)

    if config_object is not None:
        app.config.from_object(config_object)

    @app.route("/", methods=["GET"])
    def index():
        return {"message": "Application factory working"}

    return app