"""Expose the public gradebook functions."""

from collections.abc import Callable
from typing import Any


def __getattr__(name: str) -> Callable[..., Any]:
    if name == "parse_line":
        from gradebook.parsing import parse_line

        return parse_line

    if name in ("grade", "passing"):
        from gradebook import grading

        return getattr(grading, name)

    raise AttributeError(name)