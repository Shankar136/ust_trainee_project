"""Trainee API routes."""

from flask import Flask, request


def register_routes(app: Flask) -> None:

    @app.route("/api/v1/trainees", methods=["GET"])
    def list_trainees():
        return {"status_filter": request.args.get("status")}

    @app.route("/api/v1/trainees/<int:trainee_id>", methods=["GET"])
    def get_trainee(trainee_id):
        return {"id": trainee_id}

    @app.route("/api/v1/trainees", methods=["POST"])
    def create_trainee():
        return {"message": "Created"}, 201

    @app.route("/api/v1/trainees/<int:trainee_id>", methods=["PUT"])
    def replace_trainee(trainee_id):
        return {"updated": trainee_id}, 200

    @app.route("/api/v1/trainees/<int:trainee_id>", methods=["DELETE"])
    def delete_trainee(trainee_id):
        app.logger.info("Deleting trainee %s", trainee_id)
        return "", 204


# Reflection:
# Query parameters filter resources, while path parameters
# identify a specific resource.