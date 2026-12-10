"""Tests for iterators and generators."""

from pathlib import Path

from day14.assignment1_generators import (
    Roster,
    read_lines,
    parse,
    top_scorers,
    flatten,
)


def test_roster() -> None:
    assert list(Roster(["Alice", "Bob"])) == ["Alice", "Bob"]


def test_read_lines(tmp_path: Path) -> None:
    path = tmp_path / "scores.txt"
    path.write_text("Alice:92\n\nBob:55\n", encoding="utf-8")

    assert list(read_lines(path)) == ["Alice:92", "Bob:55"]


def test_parse() -> None:
    assert list(parse(["Alice:92"])) == [("Alice", 92)]


def test_top_scorers() -> None:
    records = [("Alice", 92), ("Bob", 55)]
    assert list(top_scorers(records)) == [("Alice", 92)]


def test_flatten() -> None:
    assert list(flatten([1, 2], [3], [4])) == [1, 2, 3, 4]