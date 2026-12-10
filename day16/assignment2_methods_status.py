"""HTTP methods and status codes."""

import requests

BASE = "https://jsonplaceholder.typicode.com/posts"


def classify_status(code: int) -> str:
    if 200 <= code < 300:
        return "success"
    if 400 <= code < 500:
        return "client error"
    if 500 <= code < 600:
        return "server error"
    return "unknown"


# GET twice.
r1 = requests.get(BASE, timeout=5)
r2 = requests.get(BASE, timeout=5)

print("GET identical:", r1.json() == r2.json())

# POST twice.
payload = {"title": "Training"}

p1 = requests.post(BASE, json=payload, timeout=5)
p2 = requests.post(BASE, json=payload, timeout=5)

print("POST IDs:", p1.json()["id"], p2.json()["id"])

# Status codes.
missing = requests.get(f"{BASE}/9999", timeout=5)

bad = requests.post(
    BASE,
    data="{invalid",
    headers={"Content-Type": "application/json"},
    timeout=5,
)

for r in [r1, p1, missing, bad]:
    print(r.status_code, r.reason, classify_status(r.status_code))

# GET is idempotent.
# POST is generally not idempotent.
# JSONPlaceholder simulates creation and may return the same ID.

# Reflection:
# Automatically retrying POST can create duplicate records.
# Retries must consider the HTTP method and status code.
# Actual results:
# Repeated GET requests returned identical responses.
# Both POST requests returned ID 101 because the API
# simulates resource creation without persisting data.
# The malformed request returned 500 instead of 400.
# All returned status codes were classified correctly.