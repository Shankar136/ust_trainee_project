"""Decorator metadata and factory exercises."""

from functools import wraps
from collections.abc import Callable
from typing import Any


# Demonstrate metadata loss without @wraps.
def shout_broken(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorate a function without preserving metadata."""

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return func(*args, **kwargs)

    return wrapper


def shout(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorate a function while preserving metadata."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Execute the original function."""
        return func(*args, **kwargs)

    return wrapper


def grade(score: int) -> str:
    """Convert a score to a letter grade."""
    return "A" if score >= 90 else "B"


broken = shout_broken(grade)
print("Without wraps:", broken.__name__, broken.__doc__)

grade = shout(grade)
print("With wraps:", grade.__name__, grade.__doc__)
print("Grade:", grade(95))

# Without wraps: wrapper / None
# With wraps: grade / Convert a score to a letter grade.
# Losing metadata affects debugging tools and Flask route registration.


def repeat(times: int) -> Callable:
    """Create a decorator that repeats a function."""
    if times < 1:
        raise ValueError("Times must be positive")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        """Decorate the given function."""

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            """Repeat the function and return the last result."""
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(times=3)
def ping() -> None:
    """Print a ping message."""
    print("ping!")


def require_non_empty(func: Callable[..., Any]) -> Callable[..., Any]:
    """Reject an empty first positional argument."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Validate input before executing the function."""
        if args and args[0] == "":
            raise ValueError("Text must not be empty")

        return func(*args, **kwargs)

    return wrapper


# Prediction:
# Validation runs first.
# Empty text raises ValueError before repeat executes.
# Valid text is printed twice.


@require_non_empty
@repeat(times=2)
def label(text: str) -> None:
    """Print the given text."""
    print(text)


ping()
label("Python")

try:
    label("")
except ValueError as error:
    print("ValueError:", error)

# Reflection:
# *args and **kwargs allow wrappers to accept different
# function signatures.
# Without them, passing unexpected arguments raises
# TypeError at the decorated function's call site.
