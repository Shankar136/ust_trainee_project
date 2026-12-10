"""Context manager exercises."""

import time
from types import TracebackType
from contextlib import contextmanager, suppress
from collections.abc import Iterator


class StopwatchCM:
    """Measure execution time."""

    def __init__(self, label: str) -> None:
        self.label = label
        self.elapsed = 0.0

    def __enter__(self) -> "StopwatchCM":
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        self.elapsed = time.perf_counter() - self.start
        status = "FAILED" if exc_type else "ok"
        print(f"{self.label}: {self.elapsed:.4f}s [{status}]")
        return False

    def __repr__(self) -> str:
        return f"StopwatchCM({self.label!r})"


class TransactionCM:
    """Simulate a database transaction."""

    def __enter__(self) -> "TransactionCM":
        print("BEGIN")
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        if exc_type:
            print(f"ROLLBACK ({exc_type.__name__})")
        else:
            print("COMMIT")
        return False

    def __repr__(self) -> str:
        return "TransactionCM()"


# Successful stopwatch.
with StopwatchCM("Success") as s:
    time.sleep(0.1)

# Failed stopwatch.
try:
    with StopwatchCM("Failure"):
        raise ValueError("Test failure")
except ValueError as e:
    print("Caught:", e)

# Successful transaction.
with TransactionCM():
    print("Updating records")

# Failed transaction.
try:
    with TransactionCM():
        raise ValueError("Invalid record")
except ValueError as e:
    print("Caught:", e)

# The with statement works approximately as follows:
# cm = StopwatchCM("t")
# s = cm.__enter__()
# try:
#     execute the block
# finally:
#     cm.__exit__ receives exception details or three None values.
# Returning False allows exceptions to propagate.
@contextmanager
def stopwatch(label: str) -> Iterator[None]:
    """Measure execution time using a generator."""
    start = time.perf_counter()

    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")


# Successful execution.
with stopwatch("Generator success"):
    time.sleep(0.1)

# Failed execution.
try:
    with stopwatch("Generator failure"):
        raise ValueError("Test failure")
except ValueError as e:
    print("Caught:", e)


# Demonstrate teardown without try/finally.
@contextmanager
def broken_stopwatch(label: str) -> Iterator[None]:
    start = time.perf_counter()
    yield
    print(f"{label}: {time.perf_counter() - start:.4f}s")


try:
    with broken_stopwatch("Broken stopwatch"):
        raise ValueError("Test failure")
except ValueError as e:
    print("Teardown skipped:", e)

# Without try/finally, an exception skips the teardown.
# Always protect yield with try/finally.


# Traditional exception handling.
settings = {"theme": "dark", "language": "English"}

for key in ["theme", "volume", "language"]:
    try:
        settings.pop(key)
    except KeyError:
        pass

print("Traditional:", settings)


# Using suppress.
settings = {"theme": "dark", "language": "English"}

for key in ["theme", "volume", "language"]:
    with suppress(KeyError):
        settings.pop(key)

print("Suppress:", settings)

# Reflection:
# Suppressing KeyError is acceptable when removing optional settings.
# Suppressing a database transaction error is dangerous because
# the caller may incorrectly assume the transaction succeeded.