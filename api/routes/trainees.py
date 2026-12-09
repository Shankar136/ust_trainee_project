from flask import Blueprint, request, jsonify
from dataclasses import dataclass, field
from datetime import datetime

trainees_bp = Blueprint("trainees", __name__)


@dataclass
class Trainee:
    id: int
    name: str
    score: int
    joined: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "score": self.score,
            "joined": self.joined.isoformat(),
        }


TRAINEES = [Trainee(1, "Alice", 92), Trainee(2, "Bob", 55)]
_next_id = 3


def validate_trainee_payload(data: dict | None) -> str | None:
    if not isinstance(data, dict):
        return "request body must be valid JSON"

    if "name" not in data or "score" not in data:
        return "name and score are required fields"

    if not isinstance(data["name"], str) or not data["name"].strip():
        return "name must be a non-empty string"

    if type(data["score"]) is not int or not 0 <= data["score"] <= 100:
        return "score must be an integer between 0 and 100"

    return None


def success(data=None, message=None, code=200):
    return jsonify({"status": "success", "data": data, "message": message}), code


def failure(message, code=400):
    return jsonify({"status": "error", "data": None, "message": message}), code


def find_trainee(trainee_id: int) -> Trainee | None:
    return next((t for t in TRAINEES if t.id == trainee_id), None)


# GET all trainees - Filtering and Pagination
@trainees_bp.route("", methods=["GET"])
def list_trainees():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)

    if page < 1 or per_page < 1:
        return failure("page and per_page must be positive")

    results = TRAINEES

    if request.args.get("status") == "passing":
        results = [t for t in results if t.score >= 60]

    start = (page - 1) * per_page
    items = results[start : start + per_page]

    response, code = success([t.to_dict() for t in items])
    body = response.get_json()
    body.update(page=page, per_page=per_page, total=len(results))

    return jsonify(body), code


# GET single trainee
@trainees_bp.route("/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id: int):
    t = find_trainee(trainee_id)

    if t is None:
        return failure("trainee not found", 404)

    return success(t.to_dict())


# POST - Create
@trainees_bp.route("", methods=["POST"])
def create_trainee():
    global _next_id
    data = request.get_json(silent=True)
    error = validate_trainee_payload(data)

    if error:
        return failure(error)

    t = Trainee(_next_id, data["name"], data["score"])
    TRAINEES.append(t)
    _next_id += 1

    return success(t.to_dict(), "created", 201)


# PUT - Full replacement
@trainees_bp.route("/<int:trainee_id>", methods=["PUT"])
def replace_trainee(trainee_id: int):
    t = find_trainee(trainee_id)

    if t is None:
        return failure("trainee not found", 404)

    data = request.get_json(silent=True)
    error = validate_trainee_payload(data)

    if error:
        return failure(error)

    t.name = data["name"]
    t.score = data["score"]

    return success(t.to_dict(), "replaced")


# PATCH - Partial update
@trainees_bp.route("/<int:trainee_id>", methods=["PATCH"])
def update_trainee(trainee_id: int):
    t = find_trainee(trainee_id)

    if t is None:
        return failure("trainee not found", 404)

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return failure("request body must be valid JSON")

    updated = {"name": data.get("name", t.name), "score": data.get("score", t.score)}

    error = validate_trainee_payload(updated)

    if error:
        return failure(error)

    t.name = updated["name"]
    t.score = updated["score"]

    return success(t.to_dict(), "updated")


# DELETE - Remove
@trainees_bp.route("/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id: int):
    t = find_trainee(trainee_id)

    if t is None:
        return failure("trainee not found", 404)

    TRAINEES.remove(t)
    return "", 204


# Assignment 1 - Task 1:
# POST with body: 200, {'name': 'Alice', 'score': 92}
# POST without body: 200, None

# Assignment 1 - Task 2:
# 400: request body must be valid JSON
# 400: name and score are required fields
# 400: name must be a non-empty string
# 400: score must be an integer between 0 and 100

# Assignment 1 Reflection:
# Returning an error message simplifies HTTP 400 responses.

# Assignment 2 - Task 1:
# 200: {"data": {"name": "Alice", "score": 92},
#       "message": "trainee received", "status": "success"}
# 400: {"data": null, "message": "name and score are required fields",
#       "status": "error"}

# Assignment 2 - Task 2:
# json.dumps(TRAINEES[0]) raises:
# TypeError: Object of type Trainee is not JSON serializable
# json.dumps(TRAINEES[0].to_dict()) works successfully.
# Flask 3.1 supports raw dataclasses, so json.dumps was used.

# Assignment 2 Reflection:
# to_dict() can be reused in SQLAlchemy models
# if the attributes remain the same.

# Assignment 3:
# PUT {"score": 85} -> 400, name and score are required fields.
# PATCH {"score": 85} -> 200, Alice's score updated to 85.
# DELETE trainee 3 -> 204, empty response.
# GET trainee 3 -> 404, trainee not found.

# Assignment 3 Reflection:
# A common find_trainee() function avoids repeated lookup code.
# It simplifies changes when moving to a database.

# Assignment 4:
# Wrong order: pagination before filtering returned total = 2.
# Correct order: filtering before pagination should return total = 1.

# Assignment 4:
# Wrong order: pagination before filtering returned total = 2.
# Correct order: filtering before pagination returned total = 1.
# GET response: 200, Alice, score=92, page=1, per_page=1, total=1..
