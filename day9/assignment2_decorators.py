"""Decorator exercises."""

import time
from functools import wraps
from collections.abc import Callable
from typing import Any


def announce(func: Callable[..., Any]) -> Callable[..., Any]:
    """Print messages before and after a function call."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Execute the function with announcement messages."""
        print(f">>> calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"<<< {func.__name__} done")
        return result

    return wrapper


# Manual decoration.
def greet() -> None:
    """Print a greeting."""
    print("Hello!")


greet = announce(greet)


# Decoration using @ syntax.
@announce
def farewell() -> None:
    """Print a farewell."""
    print("Goodbye!")


greet()
farewell()

# Manual decoration output:
# >>> calling greet
# Hello!
# <<< greet done

# Both forms produce the same announcement pattern.


def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    """Measure function execution time."""
    print(f"decorating {func.__name__}")

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Execute the function and measure elapsed time."""
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start

        print(f"{func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper


@timer
def slow_add(a: int, b: int) -> int:
    """Add two integers after a short delay."""
    time.sleep(0.2)
    return a + b


print(slow_add(5, 10))
print(slow_add(a=10, b=20))

# Reflection:
# Decoration happens once when the function is defined.
# Code outside the wrapper runs at definition time,
# while the wrapper executes on every function call.
# Therefore, decoration can cause side effects during import.
