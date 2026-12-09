"""Nested dictionary exercises."""

TRAINEES = {
    "T001": {
        "name": "Priya",
        "dept": "Python",
        "scores": {"week1": 88, "week2": 92, "week3": 78},
    },
    "T002": {
        "name": "Rohan",
        "dept": "Python",
        "scores": {"week1": 55, "week2": 62, "week3": 70},
    },
    "T003": {
        "name": "Sneha",
        "dept": ".NET",
        "scores": {"week1": 90, "week2": 87, "week3": 95},
    },
    "T004": {
        "name": "Aditya",
        "dept": ".NET",
        "scores": {"week1": 45, "week2": 50, "week3": 58},
    },
}


def get_average(trainee_id: str) -> float:
    """Calculate average score.

    Args:
        trainee_id: Trainee ID.

    Returns:
        Average score.

    Raises:
        ValueError: If trainee is not found.
    """
    trainee = TRAINEES.get(trainee_id)
    if trainee is None:
        raise ValueError("Trainee not found")

    scores = trainee["scores"].values()
    return round(sum(scores) / len(scores), 1)


def top_week(trainee_id: str) -> tuple[str, int]:
    """Find the highest scoring week.

    Args:
        trainee_id: Trainee ID.

    Returns:
        Highest scoring week and score.

    Raises:
        ValueError: If trainee is not found.
    """
    trainee = TRAINEES.get(trainee_id)
    if trainee is None:
        raise ValueError("Trainee not found")

    return max(trainee["scores"].items(), key=lambda x: x[1])


def add_score(trainee_id: str, week: str, score: int) -> None:
    """Add a weekly score.

    Args:
        trainee_id: Trainee ID.
        week: Week name.
        score: New score.

    Raises:
        ValueError: If trainee is not found.
    """
    trainee = TRAINEES.get(trainee_id)
    if trainee is None:
        raise ValueError("Trainee not found")

    trainee["scores"][week] = score


def safe_nested_get(data: dict, *keys: str, default: object = None) -> object:
    """Retrieve a nested value safely.

    Args:
        data: Nested dictionary.
        *keys: Keys to access.
        default: Value if a key is missing.

    Returns:
        Nested value or default.
    """
    for key in keys:
        if not isinstance(data, dict) or key not in data:
            return default
        data = data.get(key)

    return data


print(get_average("T001"))
print(top_week("T001"))
print(safe_nested_get(TRAINEES, "T001", "scores", "week1"))
print(safe_nested_get(TRAINEES, "T001", "scores", "week99", default=0))

add_score("T001", "week4", 90)
print(get_average("T001"))

# Remove the test score to restore the original dataset.
TRAINEES["T001"]["scores"].pop("week4")


def averages_dict() -> dict[str, float]:
    """Return average scores for all trainees."""
    return {tid: get_average(tid) for tid in TRAINEES}


def dept_filter(dept: str) -> dict[str, str]:
    """Filter trainees by department.

    Args:
        dept: Department name.

    Returns:
        Matching trainee IDs and names.
    """
    return {tid: t["name"] for tid, t in TRAINEES.items() if t["dept"] == dept}


def score_lookup() -> dict[str, dict[str, int]]:
    """Return trainee names mapped to weekly scores."""
    return {t["name"]: t["scores"] for t in TRAINEES.values()}


def top_performers(threshold: float = 75.0) -> dict[str, float]:
    """Find trainees above the threshold.

    Args:
        threshold: Minimum average to exceed.

    Returns:
        Matching trainee IDs and averages.
    """
    return {t["name"]: t["scores"] for _, t in TRAINEES.items()}


print(averages_dict())
print(dept_filter(".NET"))
print(score_lookup())
print(top_performers())

# Reflection:
# Dictionary comprehensions are shorter and more readable
# for simple transformations and filtering.
# For loops are better for complex logic and multiple operations.
