"""String processing functions."""


def format_name(raw: str) -> str:
    """Format a name in title case."""
    return raw.strip().title()


def is_valid_email(email: str) -> bool:
    """Check basic email validity."""
    return email.count("@") == 1 and email.index("@") > 0 and "." in email.split("@")[1]


def truncate(text: str, max_len: int, suffix: str = "...") -> str:
    """Truncate text to the given length."""
    if max_len <= len(suffix):
        raise ValueError("Invalid length")
    return text if len(text) <= max_len else text[: max_len - len(suffix)] + suffix


def extract_domain(email: str) -> str:
    """Extract the email domain."""
    return email.split("@", 1)[1]


print(format_name("ALICE SMITH"))
print(format_name(" bob jones "))
print(format_name("CHARLIE"))
print(is_valid_email("a@b.com"))
print(is_valid_email("noatsign"))
print(is_valid_email("@nodomain"))
print(truncate("Hello World", 8))
print(truncate("Hi", 10))
print(extract_domain("a@ust.com"))


def build_trainee_table(names: list[str], emails: list[str], scores: list[int]) -> str:
    """Build a formatted trainee table."""
    if not len(names) == len(emails) == len(scores):
        raise ValueError("Lists must have equal lengths")

    lines = [f"{'No':>2} {'Name':<18} {'Email':<25} {'Score':>5}"]
    lines.append("-" * 53)

    for i, (name, email, score) in enumerate(zip(names, emails, scores), 1):
        lines.append(f"{i:>2} {name:<18} {email:<25} {score:>4}")

    return "\n".join(lines)


print(
    build_trainee_table(
        ["Alice Smith", "Bob Jones"], ["alice@ust.com", "bob@gmail.com"], [92, 55]
    )
)
