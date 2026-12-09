"""While loop exercises."""


def collect_scores(batch_name: str) -> list[int]:
    """Collect valid scores until the user enters done.

    Args:
        batch_name: Name of the training batch.

    Returns:
        List of valid scores.
    """
    scores = []

    while True:
        raw = input(f"Enter score for {batch_name} (or 'done'): ")

        if raw.strip().lower() == "done":
            break

        try:
            score = int(raw)
        except ValueError:
            print(f"'{raw}' is not a valid integer.")
            continue

        if not 0 <= score <= 100:
            print(f"{score} is out of range. Enter a value between 0 and 100.")
            continue

        scores.append(score)

    print(f"Collected {len(scores)} scores for {batch_name}.")
    return scores


print(collect_scores("Batch A"))


def classify_and_count(data: list) -> dict:
    """Classify valid scores and skip invalid values.

    Args:
        data: List of values to classify.

    Returns:
        Dictionary containing category counts.
    """
    counts = {"high": 0, "medium": 0, "low": 0, "skipped": 0}

    for item in data:
        if not isinstance(item, (int, float)) or item < 0:
            counts["skipped"] += 1
            continue

        if item >= 80:
            counts["high"] += 1
        elif item >= 60:
            counts["medium"] += 1
        else:
            counts["low"] += 1

    return counts


print(classify_and_count([85, 65, 42, None, "abc", -5, 92]))
print(classify_and_count([]))


import time
from typing import Callable, Any


def retry(operation: Callable, max_attempts: int = 3, base_delay: float = 1.0) -> Any:
    """Retry an operation after failure.

    Args:
        operation: Function to execute.
        max_attempts: Maximum retry attempts.
        base_delay: Initial delay in seconds.

    Returns:
        Result of the successful operation.

    Raises:
        Exception: If all attempts fail.
        ValueError: If max_attempts is less than one.
    """
    if max_attempts < 1:
        raise ValueError("At least one attempt is required")

    attempt = 0
    last_error = RuntimeError("Operation failed")

    while attempt < max_attempts:
        try:
            result = operation()
            break
        except Exception as error:
            attempt += 1
            last_error = error

            if attempt < max_attempts:
                delay = base_delay * 2 ** (attempt - 1)
                print(f"Attempt {attempt} failed: {error}. Retrying in {delay:.1f}s...")
                time.sleep(delay)
    else:
        raise last_error

    return result


def sample_operation() -> str:
    """Simulate a failed operation."""
    raise ValueError("Connection failed")


try:
    retry(sample_operation)
except ValueError as error:
    print("All attempts failed:", error)

print(retry(lambda: "Operation successful"))


# Reflection:
# Break stops the entire loop, like ending a journey.
# Continue skips the current iteration, like skipping a bus stop.
