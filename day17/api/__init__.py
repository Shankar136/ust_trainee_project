"""Flask application factory."""

from flask import Flask
from werkzeug.utils import import_string


def create_app(config_object="config.DevelopmentConfig") -> Flask:
    app = Flask(__name__)

    config = (
        import_string(config_object)
        if isinstance(config_object, str)
        else config_object
    )
    app.config.from_object(config())

    @app.route("/", methods=["GET"])
    def index():
        return {"message": "Application factory working"}

    from api.routes.trainees import trainees_bp

    app.register_blueprint(
        trainees_bp, url_prefix="/api/v1/trainees"
    )

    from api.routes.batches import batches_bp

    app.register_blueprint(
        batches_bp, url_prefix="/api/v1/batches"
    )

    return app