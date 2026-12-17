class TraineeError(Exception):
    status_code = 500


class RecordFormatError(TraineeError):
    status_code = 400


class ScoreRangeError(TraineeError):
    status_code = 422


class TraineeNotFoundError(TraineeError):
    status_code = 404