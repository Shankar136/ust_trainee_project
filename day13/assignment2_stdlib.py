"""Standard library exercises."""

import json
from pathlib import Path
from datetime import datetime, date, timedelta
import logging

from gradebook import parse_line, grade

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# Create the data folder.
data = Path(__file__).parent / "data"
data.mkdir(exist_ok=True)

scores = data / "scores.txt"

scores.write_text(
    "Alice:92\nBob:55\nCharlie:78\nDiana:88\nEve:45",
    encoding="utf-8",
)

records = [
    parse_line(line)
    for line in scores.read_text(encoding="utf-8").splitlines()
]

payload = {
    "generated": datetime.now().isoformat(timespec="seconds"),
    "count": len(records),
    "records": [
        {"name": name, "score": score, "grade": grade(score)}
        for name, score in records
    ],
}

# Write JSON.
with (data / "results.json").open("w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

# Read JSON.
with (data / "results.json").open(encoding="utf-8") as f:
    parsed = json.load(f)

assert parsed["count"] == len(parsed["records"])

log.info("Round trip successful")
log.info("Records: %d", parsed["count"])

generated = datetime.strptime(
    parsed["generated"], "%Y-%m-%dT%H:%M:%S"
)

print(generated.strftime("%d %b %Y, %H:%M"))
print(json.dumps(parsed, indent=2))


def days_until(deadline_iso: str) -> int:
    """Calculate the number of days until a deadline."""
    deadline = date.fromisoformat(deadline_iso)
    return (deadline - date.today()).days


# Calculate days until next month.
deadline = date.today().replace(day=28) + timedelta(days=4)
deadline = deadline.replace(day=1)

print("Deadline:", deadline.isoformat())
print("Days remaining:", days_until(deadline.isoformat()))

# Handle invalid JSON.
try:
    json.loads('{"name": "Alice",}')
except json.JSONDecodeError as e:
    log.error(
        "Invalid JSON at line %d, column %d, position %d",
        e.lineno,
        e.colno,
        e.pos,
    )

# Reflection:
# ISO 8601 provides a consistent date format across systems.
# Human-readable formats should only be used for display.
# A date such as 29/07/26 can cause parsing problems
# when systems expect different date formats.