"""Iterator and generator exercises."""

from collections.abc import Iterator

# Manual iteration.
scores = [92, 55, 78]
it = iter(scores)

try:
    print(next(it))
    print(next(it))
    print(next(it))
    print(next(it))
except StopIteration:
    print("StopIteration caught")

# A for loop catches StopIteration automatically.

# Iterator exhaustion.
it = iter(scores)
print(list(it))
print(list(it))
print(scores)

# The original list survives because iterators
# maintain their own position.


class Roster:
    def __init__(self, names: list[str]) -> None:
        self.names = names

    def __iter__(self) -> Iterator[str]:
        return iter(self.names)


roster = Roster(["Alice", "Bob", "Charlie"])

# For loop.
for name in roster:
    print(name)

# List conversion.
print(list(roster))

# Unpacking.
a, b, c = roster
print(a, b, c)


import logging
from pathlib import Path
from itertools import islice
from contextlib import closing
from collections.abc import Iterable

from day13.gradebook.parsing import parse_line

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger(__name__)


def read_lines(path: Path) -> Iterator[str]:
    with path.open(encoding="utf-8") as f:
        for count, line in enumerate(f, 1):
            log.info("Lines read: %d", count)
            if line.strip():
                yield line.strip()


def parse(lines: Iterable[str]) -> Iterator[tuple[str, int]]:
    for line in lines:
        yield parse_line(line)


def top_scorers(
    records: Iterable[tuple[str, int]], mark: int = 75
) -> Iterator[tuple[str, int]]:
    return (r for r in records if r[1] >= mark)


def flatten(*iterables: Iterable[int]) -> Iterator[int]:
    for items in iterables:
        yield from items


if __name__ == "__main__":
    # Generate 1000 records.
    path = Path(__file__).parent / "scores.txt"

    with path.open("w", encoding="utf-8") as f:
        for i in range(1, 1001):
            score = 85 if i % 2 else 60
            f.write(f"Trainee {i}:{score}\n")

    # Consume only five matching records.
    with closing(read_lines(path)) as lines:
        results = top_scorers(parse(lines))
        print(list(islice(results, 5)))

    print(list(flatten([1, 2], [3, 4], [5, 6])))

# Reflection:
# Generators process large files without loading everything
# into memory. They are useful when processing millions
# of records with limited available RAM.