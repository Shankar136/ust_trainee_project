from api import create_app

client = create_app().test_client()
base = "/api/v1/trainees"

calls = [
    ("GET", base + "?status=active"),
    ("GET", base + "/7"),
    ("POST", base),
    ("PUT", base + "/7"),
    ("DELETE", base + "/7"),
    ("DELETE", base),
]

for method, url in calls:
    r = client.open(url, method=method)
    print(method, url, r.status_code, r.get_data(as_text=True))

    # Automatic method restriction:
# DELETE /api/v1/trainees
# Status: 405 Method Not Allowed
# The method is not allowed for the requested URL.