"""Set fundamentals and operations."""

from typing import Callable


def unique_cities(trainees: list[dict]) -> list[str]:
    """Find unique cities.

    Args:
        trainees: List of trainee records.

    Returns:
        Sorted unique cities.
    """
    return sorted({t["city"] for t in trainees})


def fast_lookup(items: list[str]) -> Callable[[str], bool]:
    """Create a fast membership checker.

    Args:
        items: List of names.

    Returns:
        Membership checking function.
    """
    values = set(items)
    return lambda name: name in values


def safe_discard_all(s: set, to_remove: list) -> set:
    """Safely remove items from a set.

    Args:
        s: Original set.
        to_remove: Items to remove.

    Returns:
        Modified set.
    """
    for item in to_remove:
        s.discard(item)

    return s


print(
    unique_cities(
        [
            {"city": "Chennai"},
            {"city": "Mumbai"},
            {"city": "Chennai"},
        ]
    )
)

checker = fast_lookup(["Alice", "Bob", "Charlie"])

print(checker("Alice"))
print(checker("Diana"))
print(safe_discard_all({1, 2, 3, 4}, [2, 5]))

PERMISSIONS = {
    "alice": {"read", "write", "delete", "admin"},
    "bob": {"read", "write"},
    "charlie": {"read"},
    "diana": {"read", "write", "delete"},
    "eve": {"read", "admin"},
}


def users_with_permission(perm: str, permissions: dict) -> set[str]:
    """Find users with a specific permission.

    Args:
        perm: Required permission.
        permissions: User permission mapping.

    Returns:
        Matching usernames.
    """
    return {user for user, p in permissions.items() if perm in p}


def users_with_all(perms: set[str], permissions: dict) -> set[str]:
    """Find users with all required permissions.

    Args:
        perms: Required permissions.
        permissions: User permission mapping.

    Returns:
        Matching usernames.
    """
    return {user for user, p in permissions.items() if perms <= p}


def users_with_any(perms: set[str], permissions: dict) -> set[str]:
    """Find users with at least one permission.

    Args:
        perms: Required permissions.
        permissions: User permission mapping.

    Returns:
        Matching usernames.
    """
    return {user for user, p in permissions.items() if perms & p}


def missing_permissions(
    username: str, required: set[str], permissions: dict
) -> set[str]:
    """Find missing permissions.

    Args:
        username: User name.
        required: Required permissions.
        permissions: User permission mapping.

    Returns:
        Missing permissions.

    Raises:
        KeyError: If the user is not found.
    """
    if username not in permissions:
        raise KeyError(username)

    return required - permissions[username]


def can_elevate(username: str, permissions: dict) -> bool:
    """Check permission elevation eligibility.

    Args:
        username: User name.
        permissions: User permission mapping.

    Returns:
        True if eligible.
    """
    p = permissions.get(username, set())
    return {"read", "write"} <= p and "admin" not in p


print(users_with_permission("admin", PERMISSIONS))
print(users_with_all({"read", "write", "delete"}, PERMISSIONS))
print(users_with_any({"delete", "admin"}, PERMISSIONS))
print(missing_permissions("bob", {"read", "write", "delete", "admin"}, PERMISSIONS))
print(can_elevate("bob", PERMISSIONS))
print(can_elevate("alice", PERMISSIONS))
print(can_elevate("charlie", PERMISSIONS))

# Reflection:
# Sets use hash tables for average O(1) membership checks.
# Lists require O(n) searching.
# The difference becomes noticeable with thousands of items
# and repeated membership checks.
