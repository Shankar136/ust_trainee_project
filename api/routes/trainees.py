from flask import Blueprint, request, jsonify

trainees_bp = Blueprint("trainees", __name__)


def validate_trainee_payload(data: dict | None) -> str | None:
    """Validate trainee details."""
    if not isinstance(data, dict):
        return "request body must be valid JSON"

    if "name" not in data or "score" not in data:
        return "name and score are required fields"

    if not isinstance(data["name"], str) or not data["name"].strip():
        return "name must be a non-empty string"

    if type(data["score"]) is not int or not 0 <= data["score"] <= 100:
        return "score must be an integer between 0 and 100"

    return None


@trainees_bp.route("", methods=["POST"])
def create_trainee():
    data = request.get_json(silent=True)
    error = validate_trainee_payload(data)

    if error:
        return jsonify({"error": error}), 400

    return jsonify(data), 200


# Task 1 results:
# POST with body: 200, {'name': 'Alice', 'score': 92}
# POST without body: 200, None

# Task 2 results:
# 400: request body must be valid JSON
# 400: name and score are required fields
# 400: name must be a non-empty string
# 400: score must be an integer between 0 and 100

# Reflection:
# Returning an error message instead of raising an exception
# makes it easy to return a clear HTTP 400 response.
