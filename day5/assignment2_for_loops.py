"""For loop exercises."""


def sprint_report(sprint_num: int, tasks: list[str], statuses: list[str]) -> list[str]:
    """Generate a sprint task report.

    Args:
        sprint_num: Sprint number.
        tasks: List of task names.
        statuses: List of task statuses.

    Returns:
        Formatted report lines.

    Raises:
        ValueError: If list lengths differ.
    """
    if len(tasks) != len(statuses):
        raise ValueError("Lists must have equal lengths")

    report = []

    for i, (task, status) in enumerate(zip(tasks, statuses), start=1):
        report.append(f"Sprint {sprint_num} · Task {i}: {task} -- [{status.upper()}]")

    return report


print(sprint_report(1, ["Git setup", "Venv config"], ["done", "done"]))


def fibonacci(n: int) -> list[int]:
    """Generate the first n Fibonacci numbers.

    Args:
        n: Number of terms.

    Returns:
        List of Fibonacci numbers.

    Raises:
        ValueError: If n is less than 1.
    """
    if n < 1:
        raise ValueError("n must be at least 1")

    result = []
    a, b = 0, 1

    for _ in range(n):
        result.append(a)
        a, b = b, a + b

    return result


print(fibonacci(1))
print(fibonacci(2))
print(fibonacci(5))
print(fibonacci(8))


def build_leaderboard(names: list[str], scores: list[int]) -> list[str]:
    """Build a leaderboard ranked by score.

    Args:
        names: List of trainee names.
        scores: List of trainee scores.

    Returns:
        Formatted leaderboard lines.
    """
    ranked = sorted(zip(names, scores), key=lambda x: x[1], reverse=True)
    result = []

    for rank, (name, score) in enumerate(ranked, start=1):
        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        elif rank == 3:
            medal = "🥉"
        else:
            medal = "    "

        result.append(f"{medal} Rank {rank}: {name} -- {score} pts")

    return result


for line in build_leaderboard(["Alice", "Bob", "Charlie", "Diana"], [78, 92, 85, 61]):
    print(line)


# Reflection:
# range(len(lst)) is useful when accessing items by position,
# such as comparing or swapping neighbouring elements.
