"""Grade trainee records."""

from gradebook.parsing import PASS_MARK


def grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= PASS_MARK:
        return "C"
    return "F"


def passing(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    return [record for record in records if record[1] >= PASS_MARK]


if __name__ == "__main__":
    print(grade(92))