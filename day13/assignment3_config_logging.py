"""Regex, configuration and logging exercises."""

import re
import os
import logging
from pathlib import Path
from dotenv import load_dotenv

folder = Path(__file__).parent
load_dotenv(folder / ".env")

DATA_DIR = os.environ["DATA_DIR"]
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

pattern = re.compile(r"^T-\d{4}$")


def is_valid_id(tid: str) -> bool:
    return bool(pattern.fullmatch(tid))


def extract_ids(text: str) -> list[str]:
    return re.findall(r"\bT-\d{4}\b", text)


def redact(text: str) -> str:
    return re.sub(r"\b(T-)\d{4}\b", r"\g<1>****", text)


# Logging configuration.
log = logging.getLogger(__name__)
log.setLevel(LOG_LEVEL)

console = logging.StreamHandler()
console.setLevel(logging.INFO)

file = logging.FileHandler(folder / "run.log")
file.setLevel(logging.DEBUG)

fmt = logging.Formatter(
    "%(asctime)s %(levelname)s %(name)s: %(message)s"
)

console.setFormatter(fmt)
file.setFormatter(fmt)

log.addHandler(console)
log.addHandler(file)

# Regex tests.
for tid in ["T-1041", "T-9", "XT-1041", "T-10411"]:
    log.info("%s: %s", tid, is_valid_id(tid))

text = "T-1041 passed, T-2210 failed"

log.info("Extracted: %s", extract_ids(text))
log.info("Redacted: %s", redact(text))

# Five logging levels.
log.debug("Debug message")
log.info("Information message")
log.warning("Warning message")
log.error("Error message")
log.critical("Critical message")

try:
    int("abc")
except ValueError:
    log.exception("Parsing failed")

log.info("Program continued")

# Reflection:
# File logging helps developers investigate problems
# even when nobody is watching the console.
# Timestamps and tracebacks help identify the cause.