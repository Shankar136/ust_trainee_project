"""Save and restore gradebook records."""

import json
from pathlib import Path

from .models import TraineeRecord
from .errors import GradebookError


def save(records: list[TraineeRecord], path: str) -> None:
    try:
        data = [r.to_dict() for r in records]
        Path(path).write_text(
            json.dumps(data, indent=4), encoding="utf-8"
        )
    except OSError as e:
        raise GradebookError(str(e)) from e


def load(path: str) -> list[TraineeRecord]:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return [TraineeRecord.from_dict(r) for r in data]
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise GradebookError(str(e)) from e