# Reference solution written by hand to validate the task's tests. NOT an AI answer.
import re

UNITS = {"d": 86400, "h": 3600, "m": 60, "s": 1}
PATTERN = re.compile(r"(?:([0-9]+)d)? *(?:([0-9]+)h)? *(?:([0-9]+)m)? *(?:([0-9]+)s)?", re.ASCII)


def parse_duration(text: str) -> int:
    match = PATTERN.fullmatch(text.strip())
    if not text.strip() or not match or not any(match.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    return sum(int(n) * UNITS[u] for n, u in zip(match.groups(), "dhms") if n)
