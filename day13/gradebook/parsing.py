"""Parse trainee records."""

PASS_MARK = 60


def parse_line(raw: str) -> tuple[str, int]:
    name, score = raw.split(":")
    name = name.strip()
    score = int(score)

    if not name or not 0 <= score <= 100:
        raise ValueError("Invalid trainee record")

    return name.title(), score


if __name__ == "__main__":
    print(parse_line("demo:75"))