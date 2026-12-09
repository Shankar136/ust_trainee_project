"""Shipping fee calculator."""


def shipping_fee(weight_kg: float, destination: str) -> float:
    """Calculate shipping charges.

    Args:
        weight_kg: Package weight in kilograms.
        destination: Shipping destination.

    Returns:
        Shipping fee in rupees.

    Raises:
        ValueError: If weight or destination is invalid.
    """
    if weight_kg <= 0:
        raise ValueError("Weight must be positive")

    if destination == "local":
        return 50.0
    elif destination == "national":
        if weight_kg <= 5:
            return 80.0
        elif weight_kg <= 10:
            return 120.0
        else:
            return 180.0
    elif destination == "international":
        return 500.0 + 30.0 * weight_kg
    else:
        raise ValueError(f"Unknown destination '{destination}'")


print(shipping_fee(3.0, "local"))
print(shipping_fee(3.0, "national"))
print(shipping_fee(7.5, "national"))
print(shipping_fee(2.0, "international"))


def signal_action(colour: str, is_emergency: bool = False) -> str:
    """Return the appropriate traffic signal action.

    Args:
        colour: Traffic signal colour.
        is_emergency: Whether an emergency vehicle is present.

    Returns:
        Action to be taken by the driver.
    """
    action = "Yield to emergency vehicle" if is_emergency else None

    if action:
        return action

    colour = colour.lower()

    if colour == "red":
        return "Stop"
    if colour == "amber":
        return "Prepare to stop"
    if colour == "green":
        return "Go"

    return "Stop and assess"


print(signal_action("RED"))
print(signal_action("amber"))
print(signal_action("green"))
print(signal_action("blue"))
print(signal_action("red", True))


def validate_user_clean(user: object) -> str:
    """Validate user details using guard clauses.

    Args:
        user: User information.

    Returns:
        User validation status.
    """
    if user is None:
        return "no user"

    if not isinstance(user, dict):
        return "not a dict"

    if "email" not in user or "@" not in user.get("email", ""):
        return "invalid email"

    if user.get("age", 0) < 18:
        return "underage"

    return "valid"


print(validate_user_clean(None))
print(validate_user_clean("Alice"))
print(validate_user_clean({"email": "alice"}))
print(validate_user_clean({"email": "alice@ust.com", "age": 16}))
print(validate_user_clean({"email": "alice@ust.com", "age": 21}))

for weight, dest in [(5.0, "express"), (0.0, "local")]:
    try:
        shipping_fee(weight, dest)
    except ValueError as error:
        print(error)
# Reflection:
# Guard clauses reduce nested conditions and improve readability.
# Each validation condition can be tested independently.
