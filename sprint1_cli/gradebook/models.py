"""Trainee data model."""

from dataclasses import dataclass, field

from .errors import ScoreRangeError, RecordFormatError


@dataclass
class TraineeRecord:
    name: str
    score: int
    tags: list[str] = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise RecordFormatError("Name is required")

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

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "score": self.score,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "TraineeRecord":
        return cls(data["name"], data["score"], data["tags"])