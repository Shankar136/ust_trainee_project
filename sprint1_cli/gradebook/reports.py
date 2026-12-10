"""Gradebook reports."""

from typing import Any
from statistics import mean
from collections import Counter

from .models import TraineeRecord


def list_records(
    records: list[TraineeRecord], passing_only: bool = False
) -> list[TraineeRecord]:
    return sorted(
        [r for r in records if not passing_only or r.score >= 60],
        key=lambda r: r.score,
        reverse=True,
    )


def summarise(records: list[TraineeRecord]) -> dict[str, Any]:
    scores = [r.score for r in records]

    return {
        "count": len(scores),
        "mean": round(mean(scores), 2) if scores else 0,
        "min": min(scores, default=0),
        "max": max(scores, default=0),
        "grades": dict(Counter(r.grade for r in records)),
    }