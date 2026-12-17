from api.exceptions import RecordFormatError, ScoreRangeError, TraineeNotFoundError
from flask import Blueprint, request, jsonify
from sqlalchemy import select
from api.extensions import db
from api.models import Trainee

trainees_bp = Blueprint("trainees", __name__)


def success(data=None, message=None, code=200):
    return jsonify(status="success", data=data, message=message), code


def failure(message, code=400):
    return jsonify(status="error", data=None, message=message), code


def validate_trainee_payload(data):
    if not isinstance(data, dict) or not {"name", "score"} <= data.keys():
        raise RecordFormatError("Invalid record")

    if not isinstance(data["name"], str) or not data["name"].strip():
        raise RecordFormatError("Invalid name")

    if type(data["score"]) is not int or not 0 <= data["score"] <= 100:
        raise ScoreRangeError("Invalid score")


@trainees_bp.get("")
def list_trainees():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    if page < 1 or per_page < 1:
        return failure("Invalid pagination")

    stmt = select(Trainee)

    if request.args.get("status") == "passing":
        stmt = stmt.where(Trainee.score >= 60)

    total = db.session.scalar(
        select(db.func.count()).select_from(stmt.subquery())
    )

    stmt = stmt.order_by(Trainee.id)
    stmt = stmt.limit(per_page).offset((page - 1) * per_page)
    trainees = db.session.scalars(stmt).all()

    return jsonify(
        status="success",
        data=[t.to_dict() for t in trainees],
        message=None,
        page=page,
        per_page=per_page,
        total=total,
    )


@trainees_bp.get("/<int:trainee_id>")
def get_trainee(trainee_id):
    trainee = db.session.get(Trainee, trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    return success(trainee.to_dict())


@trainees_bp.post("")
def create_trainee():
    data = request.get_json(silent=True)
    error = validate_trainee_payload(data)

    if error:
        return failure(error)

    trainee = Trainee(name=data["name"], score=data["score"])
    db.session.add(trainee)
    db.session.commit()

    return success(trainee.to_dict(), "Created", 201)


@trainees_bp.route("/<int:trainee_id>", methods=["PUT", "PATCH"])
def update_trainee(trainee_id):
    trainee = db.session.get(Trainee, trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return failure("Invalid JSON body")

    if request.method == "PATCH":
        data = {
            "name": data.get("name", trainee.name),
            "score": data.get("score", trainee.score),
        }

    error = validate_trainee_payload(data)

    if error:
        return failure(error)

    trainee.name = data["name"]
    trainee.score = data["score"]
    db.session.commit()

    message = "Replaced" if request.method == "PUT" else "Updated"
    return success(trainee.to_dict(), message)


@trainees_bp.delete("/<int:trainee_id>")
def delete_trainee(trainee_id):
    trainee = db.session.get(Trainee, trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    db.session.delete(trainee)
    db.session.commit()

    return "", 204