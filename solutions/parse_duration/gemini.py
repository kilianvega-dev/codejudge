# model: Gemini free tier, logged out (gemini.google.com, mode "Automático"), collected 2026-12-10, first answer, unedited

from __future__ import annotations

import re

_UNIT_SECONDS: dict[str, int] = {
    "d": 86_400,
    "h": 3_600,
    "m": 60,
    "s": 1,
}

_UNIT_RANK: dict[str, int] = {
    "d": 0,
    "h": 1,
    "m": 2,
    "s": 3,
}

_TOKEN_RE = re.compile(r"([0-9]+)([dhms])")
_FULL_RE = re.compile(r"\A[ \t\r\n\f\v]*(?:[0-9]+[dhms](?:[ \t\r\n\f\v]+[0-9]+[dhms])*)[ \t\r\n\f\v]*\Z")


def parse_duration(text: str) -> int:
    """Parse a duration string such as '1h30m' into total seconds."""
    if not isinstance(text, str) or not _FULL_RE.match(text):
        raise ValueError(f"Invalid duration: {text!r}")

    total = 0
    prev_rank = -1

    for match in _TOKEN_RE.finditer(text):
        num_str, unit = match.group(1), match.group(2)
        rank = _UNIT_RANK[unit]
        if rank <= prev_rank:
            raise ValueError(f"Invalid or out-of-order unit {unit!r} in duration: {text!r}")
        prev_rank = rank
        total += int(num_str, 10) * _UNIT_SECONDS[unit]

    return total
