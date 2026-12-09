"""Closure and factory function exercises."""

from collections.abc import Callable


def make_multiplier(factor: int) -> Callable[[int], int]:
    """Create a multiplier.

    Args:
        factor: Multiplication factor.

    Returns:
        Multiplier function.
    """

    def multiply(n: int) -> int:
        """Multiply the input by the captured factor.

        Args:
            n: Input number.

        Returns:
            Multiplied value.
        """
        return n * factor

    return multiply


def make_validator(
    min_val: int, max_val: int, field: str = "value"
) -> Callable[[int], str]:
    """Create a range validator.

    Args:
        min_val: Minimum value.
        max_val: Maximum value.
        field: Field name.

    Returns:
        Validator function.
    """

    def validate(n: int) -> str:
        """Validate an integer.

        Args:
            n: Input value.

        Returns:
            Validation message.
        """
        if min_val <= n <= max_val:
            return "valid"
        return f"{field} must be between {min_val} and {max_val}"

    return validate


def make_accumulator(initial: int = 0) -> Callable[[int], int]:
    """Create a running total.

    Args:
        initial: Starting value.

    Returns:
        Accumulator function.
    """
    total = initial

    def accumulate(n: int) -> int:
        """Update the running total.

        Args:
            n: Value to add.

        Returns:
            Updated total.
        """
        nonlocal total
        total += n
        return total

    return accumulate


def make_logger(prefix: str, *, uppercase: bool = False) -> Callable[[str], None]:
    """Create a customised logger.

    Args:
        prefix: Log prefix.
        uppercase: Convert message to uppercase.

    Returns:
        Logger function.
    """

    def log(message: str) -> None:
        """Print a log message.

        Args:
            message: Message to print.
        """
        print(f"{prefix}: {message.upper() if uppercase else message}")

    return log


double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))
print(triple(5))
print(double(triple(4)))

validate_score = make_validator(0, 100, "score")
print(validate_score(85))
print(validate_score(105))

acc = make_accumulator()
print(acc(10))
print(acc(5))
print(acc(20))

info = make_logger("[INFO]")
error = make_logger("[ERROR]", uppercase=True)

info("server started")
error("connection lost")

# Reflection:
# nonlocal allows modification of the enclosing variable.
# Without it, total becomes local and causes UnboundLocalError.
# This follows the LEGB scope rule.
# The validator does not need nonlocal because it only reads
# the captured variables.
