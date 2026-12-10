"""Custom gradebook exceptions."""


class GradebookError(Exception):
    pass


class RecordFormatError(GradebookError):
    pass


class ScoreRangeError(GradebookError):
    def __init__(self, value: int) -> None:
        self.value = value
        super().__init__(f"Score must be 0-100, got {value}")