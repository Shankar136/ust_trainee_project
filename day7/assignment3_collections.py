"""Grouping and counting exercises."""

from collections import defaultdict, Counter

EVENTS = [
    ("Alice", "Python", "pass"),
    ("Bob", "Git", "fail"),
    ("Charlie", "Python", "pass"),
    ("Alice", "Git", "pass"),
    ("Bob", "Python", "fail"),
    ("Diana", "Python", "pass"),
    ("Charlie", "Git", "pass"),
    ("Diana", "Git", "fail"),
    ("Eve", "Python", "fail"),
    ("Eve", "Git", "fail"),
]


# Without defaultdict:
# groups = {}
# for name, module, _ in events:
#     if name not in groups:
#         groups[name] = []
#     groups[name].append(module)


def trainee_modules(events: list) -> dict[str, list[str]]:
    """Group attempted modules by trainee.

    Args:
        events: List of trainee events.

    Returns:
        Modules attempted by each trainee.
    """
    groups = defaultdict(list)

    for name, module, _ in events:
        groups[name].append(module)

    return dict(groups)


def pass_by_module(events: list) -> dict[str, set[str]]:
    """Group passing trainees by module.

    Args:
        events: List of trainee events.

    Returns:
        Passing trainees for each module.
    """
    groups = defaultdict(set)

    for name, module, outcome in events:
        if outcome == "pass":
            groups[module].add(name)

    return dict(groups)


def outcome_counts(events: list) -> dict[str, Counter]:
    """Count outcomes by module.

    Args:
        events: List of trainee events.

    Returns:
        Outcome counts for each module.
    """
    counts = defaultdict(Counter)

    for _, module, outcome in events:
        counts[module][outcome] += 1

    return dict(counts)


def top_modules(events: list, n: int = 3) -> list[tuple[str, int]]:
    """Find the most attempted modules.

    Args:
        events: List of trainee events.
        n: Number of modules to return.

    Returns:
        Modules ranked by attempt count.
    """
    return Counter(module for _, module, _ in events).most_common(n)


print(trainee_modules(EVENTS))
print(pass_by_module(EVENTS))
print(outcome_counts(EVENTS))
print(top_modules(EVENTS))

# Reflection:
# defaultdict saves two lines by automatically
# initializing missing keys.
# Counter simplifies counting repeated values.
