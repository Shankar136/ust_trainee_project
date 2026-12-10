"""Trainee Blueprint routes."""

from flask import Blueprint, request, current_app

trainees_bp = Blueprint("trainees", __name__)


@trainees_bp.route("", methods=["GET"])
def list_trainees():
    return {"status_filter": request.args.get("status")}


@trainees_bp.route("/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id):
    return {"id": trainee_id}


@trainees_bp.route("", methods=["POST"])
def create_trainee():
    return {"message": "Created"}, 201


@trainees_bp.route("/<int:trainee_id>", methods=["PUT"])
def replace_trainee(trainee_id):
    return {"updated": trainee_id}, 200


@trainees_bp.route("/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id):
    current_app.logger.info("Deleting trainee %s", trainee_id)
    return "", 204

@trainees_bp.before_request
def log_request():
    current_app.logger.info(
        "%s %s", request.method, request.path
    )


# Query parameters filter resources.
# Path parameters identify specific resources.