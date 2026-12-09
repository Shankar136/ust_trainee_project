"""Dictionary fundamentals and methods."""

CONFIG: dict[str, object] = {
    "host": "localhost",
    "port": 5000,
    "debug": False,
    "max_connections": 100,
    "db_name": "trainee_db",
}


def get_config(key: str, default: object = None) -> object:
    """Get a configuration value.

    Args:
        key: Configuration key.
        default: Value if key is missing.

    Returns:
        Configuration value or default.
    """
    return CONFIG.get(key, default)


def update_config(updates: dict[str, object]) -> None:
    """Update configuration values.

    Args:
        updates: New configuration values.
    """
    for key, value in updates.items():
        old = CONFIG.get(key)
        if key not in CONFIG or old != value:
            print(f"{key}: {old} --> {value}")

    CONFIG.update(updates)


def reset_config(key: str) -> bool:
    """Remove a configuration key.

    Args:
        key: Key to remove.

    Returns:
        True if removed, otherwise False.
    """
    missing = object()
    return CONFIG.pop(key, missing) is not missing


def describe_config() -> list[str]:
    """Describe the configuration.

    Returns:
        Formatted configuration details.
    """
    return [f"{k} = {v} ({type(v).__name__})" for k, v in CONFIG.items()]


print(get_config("host"))
print(get_config("missing"))
print(get_config("missing", "default"))

update_config({"debug": True, "port": 8080})

print(reset_config("debug"))
print(reset_config("missing_key"))

for line in describe_config():
    print(line)

# Reflection:
# [] raises KeyError when a key is missing.
# get() returns a default value instead.
# In Flask, request.args.get("page", 1) avoids errors
# when the page parameter is missing.
