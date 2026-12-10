"""Tests for the gradebook application."""

from pathlib import Path

import pytest

from gradebook.models import TraineeRecord
from gradebook.errors import RecordFormatError, ScoreRangeError
from gradebook.parsing import parse_line, load_file
from gradebook.reports import list_records, summarise
from gradebook.storage import save, load


def test_parse() -> None:
    assert parse_line("alice:92").name == "Alice"


@pytest.mark.parametrize("raw", ["invalid", "Alice:x", ":55"])
def test_invalid_record(raw: str) -> None:
    with pytest.raises(RecordFormatError):
        parse_line(raw)


@pytest.mark.parametrize(
    "score, expected",
    [(0, "F"), (60, "C"), (75, "B"), (90, "A"), (100, "A")],
)
def test_grade(score: int, expected: str) -> None:
    assert TraineeRecord("Alice", score).grade == expected


def test_invalid_score() -> None:
    with pytest.raises(ScoreRangeError) as exc:
        TraineeRecord("Eve", 150)
    assert exc.value.value == 150


def test_storage(tmp_path: Path) -> None:
    records = [TraineeRecord("Alice", 92)]
    path = str(tmp_path / "state.json")
    save(records, path)
    assert load(path) == records


def test_reports() -> None:
    records = [
        TraineeRecord("Alice", 92),
        TraineeRecord("Bob", 55),
    ]
    assert summarise(records)["mean"] == 73.5
    assert len(list_records(records, True)) == 1


def test_load_file(tmp_path: Path) -> None:
    path = tmp_path / "scores.txt"
    path.write_text("Alice:92\nInvalid", encoding="utf-8")
    assert len(load_file(str(path))) == 1

def test_missing_file(tmp_path: Path) -> None:
    from gradebook.errors import GradebookError

    with pytest.raises(GradebookError):
        load_file(str(tmp_path / "missing.txt"))


def test_invalid_json(tmp_path: Path) -> None:
    from gradebook.errors import GradebookError

    path = tmp_path / "invalid.json"
    path.write_text("invalid json", encoding="utf-8")

    with pytest.raises(GradebookError):
        load(str(path))