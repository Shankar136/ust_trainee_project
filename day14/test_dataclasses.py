"""Tests for dataclasses and optional types."""

import pytest

from day14.assignment2_dataclasses import (
    TraineeRecord,
    ScoreRangeError,
    Ranked,
    Slot,
    find,
    best_by_tag,
    load_score,
)


def test_record() -> None:
    assert TraineeRecord("Alice", 92).grade == "A"


def test_tags() -> None:
    a = TraineeRecord("Alice", 92)
    b = TraineeRecord("Bob", 78)
    a.tags.append("Python")
    assert b.tags == []


def test_invalid_score() -> None:
    with pytest.raises(ScoreRangeError):
        TraineeRecord("Alice", 150)


def test_ordering() -> None:
    assert Ranked(55, "Bob") < Ranked(92, "Alice")


def test_slot() -> None:
    assert {Slot("Monday", 10): "Python"}[Slot("Monday", 10)] == "Python"


def test_find() -> None:
    roster = [TraineeRecord("Alice", 92)]
    assert find(roster, "Alice") == roster[0]
    assert find(roster, "John") is None


def test_best_by_tag() -> None:
    roster = [
        TraineeRecord("Alice", 92, ["Python"]),
        TraineeRecord("Bob", 78, ["Python"]),
    ]
    assert best_by_tag(roster, "Python") == roster[0]
    assert best_by_tag(roster, "Java") is None


def test_load_score() -> None:
    assert load_score("85") == 85
    assert load_score("abc") == "Invalid score"