"""Exception handling exercises."""

from pathlib import Path

# ValueError
try:
    int("abc")
except ValueError as e:
    print(f"ValueError: {e}")

# TypeError
try:
    len(42)
except TypeError as e:
    print(f"TypeError: {e}")

# KeyError
try:
    {}["missing"]
except KeyError as e:
    print(f"KeyError: {e}")

# IndexError
try:
    [1, 2][9]
except IndexError as e:
    print(f"IndexError: {e}")

# AttributeError
try:
    "hello".append("!")
except AttributeError as e:
    print(f"AttributeError: {e}")

# FileNotFoundError
try:
    Path("missing_day12.txt").read_text()
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")

# Catch both exceptions using their parent class.
for data, key in [({}, "missing"), ([1, 2], 9)]:
    try:
        data[key]
    except LookupError as e:
        print(f"LookupError: {type(e).__name__}: {e}")

# LookupError catches both KeyError and IndexError
# because they inherit from LookupError.

def safe_load(path: str) -> list[int]:
    """Load integer scores from a file."""
    f = open(path, encoding="utf-8")

    try:
        scores = [int(line) for line in f.read().splitlines()]
    except ValueError as e:
        print(f"Corrupt file: {e}")
        return []
    else:
        print(f"{len(scores)} scores loaded")
        return scores
    finally:
        f.close()
        print("closed")


# Create test files.
folder = Path(__file__).parent

good = folder / "good.txt"
corrupt = folder / "corrupt.txt"

good.write_text("92\n55\n78", encoding="utf-8")
corrupt.write_text("92\nabc\n78", encoding="utf-8")

print(safe_load(str(good)))
print(safe_load(str(corrupt)))

try:
    safe_load(str(folder / "missing.txt"))
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")

# FileNotFoundError propagates to the caller because
# safe_load handles corrupt content, not missing files.

# Reflection:
# If success-path code raises ValueError inside try,
# it could be incorrectly treated as corrupt file data.
# Placing success code in else allows that error to propagate.
# Finally ensures the file closes even when returning.