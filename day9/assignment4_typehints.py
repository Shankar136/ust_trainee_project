"""Type hint exercises."""


def average(scores: list[int]) -> float:
    """Calculate the average score."""
    return sum(scores) / len(scores)


# float because division returns a decimal value.


def tally(grades: list[str]) -> dict[str, int]:
    """Count occurrences of each grade."""
    counts = {}

    for grade in grades:
        counts[grade] = counts.get(grade, 0) + 1

    return counts


# dict[str, int] because grades map to integer counts.


def parse(raw: str) -> tuple[str, int]:
    """Convert a raw record into a name and score."""
    name, score = raw.split(":")
    return name.strip().title(), int(score)


# tuple[str, int] because the result contains a name and score.


def unique_cities(trainees: list[dict[str, str]]) -> set[str]:
    """Return unique trainee cities."""
    return {t["city"] for t in trainees}


# set[str] because duplicate city names are removed.


def log(message: str) -> None:
    """Print a log message."""
    print(message)


# None because the function does not return a value.


print(average([85, 92, 78]))
print(tally(["A", "B", "A", "C"]))
print(parse(" alice :92"))
print(
    unique_cities(
        [
            {"city": "Chennai"},
            {"city": "Mumbai"},
            {"city": "Chennai"},
        ]
    )
)
log("Type hints completed")

RAW = [" alice :92", "BOB:55", "charlie:78 ", "diana:92", "eve:45"]


def from_rows(rows: list[str]) -> list[tuple[str, int]]:
    """Convert raw rows into trainee records."""
    return [parse(row) for row in rows]


def summarise(records: list[tuple[str, int]]) -> dict[str, float]:
    """Calculate summary statistics."""
    scores = [score for _, score in records]

    return {
        "count": float(len(scores)),
        "mean": sum(scores) / len(scores),
        "best": float(max(scores)),
    }


print(from_rows(RAW))
print(summarise(from_rows(RAW)))

# Incorrect type demonstration.
# A static type checker should flag the string argument.
# Python does not enforce type hints at runtime.

try:
    summarise("oops")
except (ValueError, TypeError) as error:
    print(type(error).__name__, error)

# Reflection:
# Type hints help detect incorrect arguments before execution.
# Return type hints help prevent incorrect use of function results.
# They improve readability and editor autocomplete.
