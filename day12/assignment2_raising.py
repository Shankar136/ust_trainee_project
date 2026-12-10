"""Raising and chaining exception exercises."""


def set_percentage(value: float) -> float:
    """Validate a percentage."""
    if not 0 <= value <= 100:
        raise ValueError(f"Percentage must be 0-100, got {value}")
    return value


def withdraw(balance: float, amount: float) -> float:
    """Withdraw an amount from the balance."""
    if amount < 0:
        raise ValueError(f"Negative withdrawal amount: {amount}")

    if amount > balance:
        raise ValueError(
            f"insufficient funds: balance {balance}, requested {amount}"
        )

    return balance - amount


# Percentage validation.
for value in [75.0, 120.0]:
    try:
        print("Percentage:", set_percentage(value))
    except ValueError as e:
        print(f"ValueError: {e}")


# Successful and failed withdrawals.
for amount in [50.0, -20.0, 250.0]:
    try:
        print("Remaining balance:", withdraw(100.0, amount))
    except ValueError as e:
        print(f"ValueError: {e}")



        import traceback
from functools import wraps
from collections.abc import Callable
from typing import Any


def parse_config(text: str) -> dict[str, str]:
    """Parse configuration lines with exception chaining."""
    config = {}

    for line in text.splitlines():
        try:
            key, value = line.split("=", 1)
        except ValueError as e:
            raise RuntimeError(f"config line invalid: {line}") from e

        config[key.strip()] = value.strip()

    return config


def parse_config_quiet(text: str) -> dict[str, str]:
    """Parse configuration without displaying the original cause."""
    config = {}

    for line in text.splitlines():
        try:
            key, value = line.split("=", 1)
        except ValueError:
            raise RuntimeError(f"config line invalid: {line}") from None

        config[key.strip()] = value.strip()

    return config


def audit(func: Callable[..., Any]) -> Callable[..., Any]:
    """Report failures and preserve the original exception."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            return func(*args, **kwargs)
        except Exception:
            print(f"FAILED in {func.__name__}")
            raise

    return wrapper


print(parse_config("host=localhost\nport=3306"))

# Demonstrate exception chaining.
try:
    parse_config("invalid_line")
except RuntimeError:
    traceback.print_exc()

# Demonstrate suppressed exception chaining.
try:
    parse_config_quiet("invalid_line")
except RuntimeError:
    traceback.print_exc()

# Demonstrate bare raise.
try:
    audit(parse_config)("broken_line")
except RuntimeError:
    traceback.print_exc()

# Use from e when the original cause helps debugging.
# Use from None when the underlying details are unnecessary.

# Reflection:
# Suppressing a database error could hide whether the failure
# was caused by an invalid value or a connection problem.
# Preserving the original cause makes debugging easier.