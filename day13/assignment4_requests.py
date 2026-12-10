"""HTTP requests exercises."""

import os
import logging
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

BASE = os.environ["API_BASE"]

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

session = requests.Session()
session.headers.update({"Accept": "application/json"})


def call_api(
    method: str, url: str, timeout: float = 5, **kwargs: Any
) -> Any:
    try:
        r = session.request(method, url, timeout=timeout, **kwargs)
        r.raise_for_status()
        log.info("%s status: %d", method, r.status_code)
        return r.json() if r.content else None

    except requests.exceptions.Timeout:
        log.error("API timed out")
    except requests.exceptions.ConnectionError:
        log.error("API unreachable")
    except requests.exceptions.HTTPError as e:
        log.error("Bad response: %s", e.response.status_code)
    except requests.exceptions.RequestException:
        log.exception("Request failed")

    return None

def get_user(user_id: int) -> dict | None:
    return call_api("GET", f"{BASE}/users/{user_id}")


def create_post(title: str, body: str, user_id: int) -> dict:
    return call_api(
        "POST",
        f"{BASE}/posts",
        json={"title": title, "body": body, "userId": user_id},
    ) or {}


def get_all_users() -> list[dict]:
    return call_api("GET", f"{BASE}/users") or []


if __name__ == "__main__":
    # GET
    users = call_api("GET", f"{BASE}/users")
    if users is not None:
        log.info("Fetched %d users", len(users))

    user = call_api("GET", f"{BASE}/users", params={"id": 3})
    if user:
        print(user[0]["name"])

    # POST
    post = call_api(
        "POST", f"{BASE}/posts",
        json={"title": "Training", "userId": 1},
    )
    if post:
        log.info("Created post ID: %s", post["id"])

    # PUT
    call_api("PUT", f"{BASE}/posts/1", json={"title": "Updated"})

    # DELETE
    call_api("DELETE", f"{BASE}/posts/1")

    # Failure demonstrations
    call_api("GET", f"{BASE}/users/9999")
    call_api("GET", BASE, timeout=0.001)
    call_api("GET", "https://no-such-host.invalid")


        # Task 2: Services layer.
    user = get_user(1)
    print("User:", user["name"] if user else None)

    post = create_post("Training", "Day 13 completed", 1)
    print("Post:", post)

    print("Total users:", len(get_all_users()))

    session.close()


# get_user corresponds to get_one in Sprint 4.
# create_post corresponds to create.
# get_all_users corresponds to get_all.

# Reflection:
# Without a timeout, a request can wait indefinitely
# for an unresponsive server and block the application.
# Timeouts allow the program to handle failures and continue.