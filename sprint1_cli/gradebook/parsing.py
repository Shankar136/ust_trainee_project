"""Parse and load trainee records."""

import logging
from pathlib import Path

from .models import TraineeRecord
from .errors import GradebookError, RecordFormatError


def parse_line(raw: str) -> TraineeRecord:
    try:
        name, score = raw.split(":")
        value = int(score.strip())
    except ValueError as e:
        raise RecordFormatError("Invalid record") from e

    return TraineeRecord(name.strip().title(), value)


def load_file(path: str) -> list[TraineeRecord]:
    records = []

    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except OSError as e:
        raise GradebookError(str(e)) from e

    for line in lines:
        try:
            records.append(parse_line(line))
        except GradebookError as e:
            logging.warning("Skipped %s: %s", line, e)

    return records


# Reflection:
# Validation inside the dataclass prevents invalid records
# from being created anywhere in the application.