"""HTTP request and response anatomy."""

import requests

BASE = "https://jsonplaceholder.typicode.com"

# GET request.
r = requests.get(f"{BASE}/posts/1", timeout=5)

print("Method:", r.request.method)
print("URL:", r.request.url)
print("Request headers:", dict(r.request.headers))
print("Status:", r.status_code)
print("Response headers:", dict(r.headers))
print("Body:", r.json())

# Compare json= and data=.
payload = {"title": "Training"}

r1 = requests.post(f"{BASE}/posts", json=payload, timeout=5)
r2 = requests.post(f"{BASE}/posts", data=payload, timeout=5)

print("JSON:", r1.request.headers.get("Content-Type"))
print("Data:", r2.request.headers.get("Content-Type"))

# json= sends application/json.
# data= sends application/x-www-form-urlencoded.
# Content-Type describes the body format.
# Accept specifies the preferred response format.

# Reflection:
# Inspecting outgoing requests helps identify incorrect
# methods, URLs, headers and body formats.