from flask import jsonify
from api.extensions import db
from api.exceptions import TraineeError


def register_error_handlers(app):

    @app.errorhandler(404)
    def not_found(error):
        return jsonify(
            status="error", data=None, message="Resource not found"
        ), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify(
            status="error", data=None, message="Internal server error"
        ), 500

    @app.errorhandler(TraineeError)
    def trainee_error(error):
        db.session.rollback()
        return jsonify(
            status="error", data=None, message=str(error)
        ), error.status_code