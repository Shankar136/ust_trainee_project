from flask import Flask
from api.extensions import db
from api.models import Trainee
from api.routes.trainees import trainees_bp
from api.errors import register_error_handlers


def create_app(config="config.DevelopmentConfig"):
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)

    app.register_blueprint(
        trainees_bp, url_prefix="/api/v1/trainees"
    )

    register_error_handlers(app)

    return app