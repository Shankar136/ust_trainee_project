from flask import url_for
from api import create_app

app = create_app()

with app.test_request_context():
    print(url_for("trainees.get_trainee", trainee_id=7))

client = app.test_client()

for path in ["/api/v1/trainees", "/api/v1/batches"]:
    r = client.get(path)
    print(path, r.status_code, r.json)

# Previous url_for results:
# /api/v1/trainees/7
# /api/v2/trainees/7

# Reflection:
# url_for also handles changes to route paths without
# requiring updates to hardcoded URLs throughout the app.

# The before_request hook logs trainee requests only.
# Batch requests do not trigger the trainee logging hook.