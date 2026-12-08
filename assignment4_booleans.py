"""Boolean validation and filtering."""


def is_empty_input(value: str | None) -> bool:
    """Check for empty input."""
    return not value or not value.strip()


def get_display_name(name: str | None, default: str = "Anonymous") -> str:
    """Return a name or default."""
    return (name or "").strip() or default


def count_passing(scores: list[int], threshold: int = 60) -> int:
    """Count passing scores."""
    return sum(score >= threshold for score in scores)


def find_trainee(name: str, trainees: list[dict]) -> dict | None:
    """Find a trainee by name."""
    for trainee in trainees:
        if trainee["name"].lower() == name.lower():
            return trainee
    return None


def describe_trainee(name: str, trainees: list[dict]) -> str:
    """Display trainee details."""
    trainee = find_trainee(name, trainees)
    if trainee is None:
        return f"{name} not found in the batch"

    status = "PASS" if trainee["score"] >= 60 else "FAIL"
    return f"{trainee['name']}: {trainee['score']} ({status})"


# Task 1
print(is_empty_input(None))
print(is_empty_input(""))
print(is_empty_input(" "))
print(is_empty_input("Alice"))
print(get_display_name(None))
print(get_display_name(""))
print(get_display_name("Bob"))
print(count_passing([85, 42, 91, 67, 78, 55, 96]))

# Task 2
trainees = [{"name": "Alice", "score": 92}, {"name": "Bob", "score": 55}]

print(find_trainee("alice", trainees))
print(find_trainee("charlie", trainees))
print(describe_trainee("alice", trainees))
print(describe_trainee("charlie", trainees))
