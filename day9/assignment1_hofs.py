"""Higher-order function exercises."""

from functools import reduce

RAW = [" alice :92", "BOB:55", "charlie:78 ", "diana:92", "eve:45"]


def parse(raw: str) -> tuple[str, int]:
    """Convert raw data into a name and score."""
    name, score = raw.split(":")
    return name.strip().title(), int(score)


def is_passing(record: tuple[str, int]) -> bool:
    """Check whether a trainee has passed."""
    return record[1] >= 60


def pipeline(raw: list[str]) -> list[tuple[str, int]]:
    """Parse and filter passing trainees."""
    return list(filter(is_passing, map(parse, raw)))


print(parse(" alice :92"))
print(pipeline(RAW))

# Same pipeline using list comprehension.
passing = [record for raw in RAW if is_passing(record := parse(raw))]
print(passing)

# The map/filter version is clearer because the named
# functions describe each operation.


def leaderboard(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Rank trainees by score descending and name ascending."""
    return sorted(records, key=lambda r: (-r[1], r[0]))


def top_and_bottom(records: list[tuple[str, int]]) -> tuple[str, str]:
    """Return the highest and lowest scorers' names."""
    top = max(records, key=lambda r: r[1])
    bottom = min(records, key=lambda r: r[1])
    return top[0], bottom[0]


records = pipeline(RAW)

print(leaderboard(records))
print(top_and_bottom(records))

# Calculate total using reduce and sum.
scores = [score for _, score in records]

reduce_total = reduce(lambda acc, s: acc + s, scores, 0)
sum_total = sum(scores)

print("Reduce total:", reduce_total)
print("Sum total:", sum_total)

assert reduce_total == sum_total
print("Assertion passed")

# Reflection:
# map() is useful when an existing named function is available.
# List comprehension is clearer for inline transformations
# and filtering conditions.
