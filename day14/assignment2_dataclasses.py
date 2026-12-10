"""Dataclass exercises."""

from dataclasses import dataclass, field, FrozenInstanceError


class ScoreRangeError(ValueError):
    def __init__(self, value: int) -> None:
        self.value = value
        super().__init__(f"Invalid score: {value}")


@dataclass
class TraineeRecord:
    name: str
    score: int
    tags: list[str] = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self) -> None:
        if not 0 <= self.score <= 100:
            raise ScoreRangeError(self.score)

        if self.score >= 90:
            self.grade = "A"
        elif self.score >= 75:
            self.grade = "B"
        elif self.score >= 60:
            self.grade = "C"
        else:
            self.grade = "F"


@dataclass(order=True)
class Ranked:
    score: int
    name: str


@dataclass(frozen=True)
class Slot:
    day: str
    hour: int

def find(
    roster: list[TraineeRecord], name: str
) -> TraineeRecord | None:
    return next((t for t in roster if t.name == name), None)


def best_by_tag(
    roster: list[TraineeRecord], tag: str
) -> TraineeRecord | None:
    return max(
        (t for t in roster if tag in t.tags),
        key=lambda t: t.score,
        default=None,
    )


def load_score(raw: str) -> int | str:
    try:
        return int(raw)
    except ValueError:
        return "Invalid score"


if __name__ == "__main__":
    alice = TraineeRecord("Alice", 92)

    print(alice)
    print(alice == TraineeRecord("Alice", 92))

    roster = [Ranked(92, "Alice"), Ranked(55, "Bob")]
    print(sorted(roster))

    slot = Slot("Monday", 10)
    print({slot: "Python"})

    try:
        setattr(slot, "hour", 11)
    except FrozenInstanceError as e:
        print(type(e).__name__, e)

    # FrozenInstanceError prevents field modification.

    try:
        TraineeRecord("Eve", 150)
    except ScoreRangeError as e:
        print(e)

    records = [
        TraineeRecord("Alice", 92, ["Python"]),
        TraineeRecord("Bob", 78, ["Python"]),
    ]

    result = find(records, "Alice")
    if result is not None:
        print("Found:", result.name)

    best = best_by_tag(records, "Python")
    if best is not None:
        print("Best:", best.name)

    print("Missing:", find(records, "John"))

    for raw in ["85", "abc"]:
        score = load_score(raw)
        if isinstance(score, int):
            print("Score:", score)
        else:
            print(score)


# Exceptions are better when failures need detailed handling.

# Reflection:
# Writing methods manually helped me understand how they work.
# Dataclasses generate those same methods automatically.
# Learning the manual approach first made dataclasses easier
# to understand.