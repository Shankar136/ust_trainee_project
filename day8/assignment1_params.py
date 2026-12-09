"""Function parameters exercises."""

from collections.abc import Callable


def greet(name: str, greeting: str = "Hello", *, punctuation: str = "!") -> str:
    """Generate a greeting.

    Args:
        name: Person's name.
        greeting: Greeting word.
        punctuation: Ending punctuation.

    Returns:
        Formatted greeting.
    """
    return f"{greeting}, {name}{punctuation}"


def summarise(*values: float, label: str = "Values", precision: int = 2) -> str:
    """Summarise numeric values.

    Args:
        *values: Numeric values.
        label: Summary label.
        precision: Decimal places.

    Returns:
        Formatted summary.

    Raises:
        ValueError: If no values are provided.
    """
    if not values:
        raise ValueError("No values provided")

    return (
        f"{label}: count={len(values)}, "
        f"avg={sum(values)/len(values):.{precision}f}, "
        f"min={min(values):.{precision}f}, "
        f"max={max(values):.{precision}f}"
    )


def build_record(name: str, **fields: object) -> dict[str, object]:
    """Build a trainee record.

    Args:
        name: Trainee name.
        **fields: Additional details.

    Returns:
        Trainee dictionary.
    """
    return {"name": name, **fields}


def call_all(*funcs: Callable[[int], object], value: int) -> list[object]:
    """Call multiple functions with one value.

    Args:
        *funcs: Functions to call.
        value: Input value.

    Returns:
        List of function results.
    """
    return [func(value) for func in funcs]


print(greet("Alice"))
print(greet("Bob", "Hi"))
print(greet("Charlie", punctuation="."))

print(summarise(85, 92, 55, 78))
print(summarise(60, 70, label="Scores"))

print(build_record("Alice", score=92, city="Chennai", grade="A"))
print(call_all(str, float, bool, value=1))

try:
    summarise()
except ValueError as error:
    print(error)

# Reflection:
# *args uses a tuple because positional arguments are ordered
# and do not need modification.
# **kwargs uses a dictionary because arguments have names and values.
