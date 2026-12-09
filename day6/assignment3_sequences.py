"""Copying and iteration exercises."""

import copy

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

b = matrix
c = matrix.copy()
d = copy.deepcopy(matrix)

matrix[0][0] = 99

print("Original:", matrix)
print("Alias:", b)
print("Shallow copy:", c)
print("Deep copy:", d)

# Alias and shallow copy share the nested lists.
# Deep copy creates independent nested lists.


def safe_process(records: list[list]) -> list[list]:
    """Sort nested lists without modifying the original.

    Args:
        records: Nested list of values.

    Returns:
        Independently copied and sorted nested list.
    """
    result = copy.deepcopy(records)

    for row in result:
        row.sort()

    return result


records = [[3, 1, 2], [6, 4, 5]]

print("Processed:", safe_process(records))
print("Original unchanged:", records)


def ranked_pairs(names: list[str], scores: list[int]) -> list[str]:
    """Create numbered trainee score pairs.

    Args:
        names: List of trainee names.
        scores: List of trainee scores.

    Returns:
        Formatted trainee score pairs.

    Raises:
        ValueError: If list lengths differ.
    """
    if len(names) != len(scores):
        raise ValueError("Lists must have equal lengths")

    return [
        f"{i}. {name}: {score}"
        for i, (name, score) in enumerate(zip(names, scores), start=1)
    ]


def check_batch(scores: list[int]) -> dict:
    """Check batch performance.

    Args:
        scores: List of trainee scores.

    Returns:
        Dictionary containing performance checks.
    """
    return {
        "any_distinction": any(s >= 90 for s in scores),
        "all_pass": all(s >= 60 for s in scores),
        "all_above_40": all(s > 40 for s in scores),
    }


def flatten(matrix: list[list]) -> list:
    """Flatten a nested list.

    Args:
        matrix: Two-dimensional list.

    Returns:
        Single-dimensional list.
    """
    return [item for row in matrix for item in row]


print(ranked_pairs(["Alice", "Bob", "Charlie"], [92, 55, 78]))
print(check_batch([85, 92, 67, 78, 96, 55]))
print(flatten([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))

try:
    ranked_pairs(["Alice"], [92, 55])
except ValueError as error:
    print(error)
