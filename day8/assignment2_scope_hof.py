"""Scope and first-class function exercises."""

from collections.abc import Callable

# Snippet A - Predicted output:
# enclosing - inner() reads enclosing scope.
# enclosing - outer() reads local scope.
# global - module reads global scope.

x = "global"


def outer() -> None:
    """Demonstrate enclosing scope."""
    x = "enclosing"

    def inner() -> None:
        """Read the enclosing variable."""
        print(x)

    inner()
    print(x)


outer()
print(x)

# Snippet B:
# UnboundLocalError occurs because total is treated
# as a local variable but accessed before assignment.

total = 100


# Snippet C - Fix 1: Using global.
def add_global(n: int) -> None:
    """Update the global total.

    Args:
        n: Number to add.
    """
    global total
    total += n
    print(total)


# Fix 2: Passing a parameter.
def add_clean(current: int, n: int) -> int:
    """Calculate a new total.

    Args:
        current: Current total.
        n: Number to add.

    Returns:
        Updated total.
    """
    return current + n


add_global(5)
print(add_clean(100, 5))


# Passing parameters is better because it avoids
# global state and makes testing easier.
def apply(func: Callable[[int], int], values: list[int]) -> list[int]:
    """Apply a function to every value.

    Args:
        func: Transformation function.
        values: Input integers.

    Returns:
        Transformed values.
    """
    return [func(v) for v in values]


def compose(f: Callable[[int], int], g: Callable[[int], int]) -> Callable[[int], int]:
    """Combine two functions.

    Args:
        f: Outer function.
        g: Inner function.

    Returns:
        Combined function.
    """

    def h(x: int) -> int:
        """Apply g and then f."""
        return f(g(x))

    return h


def build_pipeline(*funcs: Callable[[int], int]) -> Callable[[int], int]:
    """Chain multiple functions.

    Args:
        *funcs: Functions to execute.

    Returns:
        Pipeline function.
    """

    def pipeline(value: int) -> int:
        """Process the value through all functions."""
        for func in funcs:
            value = func(value)
        return value

    return pipeline


OPERATIONS = {
    "double": lambda n: n * 2,
    "square": lambda n: n**2,
    "negate": lambda n: -n,
    "abs": abs,
}


def run_operation(name: str, value: int) -> int | None:
    """Execute a named operation.

    Args:
        name: Operation name.
        value: Input integer.

    Returns:
        Result or None if not found.
    """
    func = OPERATIONS.get(name)
    return func(value) if func else None


print(apply(lambda n: n * 2, [1, 2, 3, 4]))

combined = compose(lambda n: n + 1, lambda n: n * 2)
print(combined(5))

pipe = build_pipeline(lambda n: n * 2, lambda n: n + 10, lambda n: n // 3)
print(pipe(5))

print(run_operation("double", 7))
print(run_operation("square", 4))
print(run_operation("unknown", 5))

# Reflection:
# A dispatch table allows new operations to be added
# without modifying existing if/elif conditions.


def apply(func: Callable[[int], int], values: list[int]) -> list[int]:
    """Apply a function to every value.

    Args:
        func: Transformation function.
        values: Input integers.

    Returns:
        Transformed values.
    """
    return [func(v) for v in values]


def compose(f: Callable[[int], int], g: Callable[[int], int]) -> Callable[[int], int]:
    """Combine two functions.

    Args:
        f: Outer function.
        g: Inner function.

    Returns:
        Combined function.
    """

    def h(x: int) -> int:
        """Apply g and then f."""
        return f(g(x))

    return h


def build_pipeline(*funcs: Callable[[int], int]) -> Callable[[int], int]:
    """Chain multiple functions.

    Args:
        *funcs: Functions to execute.

    Returns:
        Pipeline function.
    """

    def pipeline(value: int) -> int:
        """Process the value through all functions."""
        for func in funcs:
            value = func(value)
        return value

    return pipeline


OPERATIONS = {
    "double": lambda n: n * 2,
    "square": lambda n: n**2,
    "negate": lambda n: -n,
    "abs": abs,
}


def run_operation(name: str, value: int) -> int | None:
    """Execute a named operation.

    Args:
        name: Operation name.
        value: Input integer.

    Returns:
        Result or None if not found.
    """
    func = OPERATIONS.get(name)
    return func(value) if func else None


print(apply(lambda n: n * 2, [1, 2, 3, 4]))

combined = compose(lambda n: n + 1, lambda n: n * 2)
print(combined(5))

pipe = build_pipeline(lambda n: n * 2, lambda n: n + 10, lambda n: n // 3)
print(pipe(5))

print(run_operation("double", 7))
print(run_operation("square", 4))
print(run_operation("unknown", 5))

# Reflection:
# A dispatch table allows new operations to be added
# without modifying existing if/elif conditions.
