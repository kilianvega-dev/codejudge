# model: Claude Sonnet 5.5 via a Claude Code subagent (fresh context, no tools used; not the claude.ai chat), collected 2026-12-10, first answer, unedited

import re

_PATTERN = re.compile(
    r"\s*(?:([0-9]+)d)?\s*(?:([0-9]+)h)?\s*(?:([0-9]+)m)?\s*(?:([0-9]+)s)?\s*"
)
_SECONDS = (86400, 3600, 60, 1)


def parse_duration(text: str) -> int:
    match = _PATTERN.fullmatch(text)
    if match is None or all(g is None for g in match.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    return sum(int(g) * s for g, s in zip(match.groups(), _SECONDS) if g is not None)


if __name__ == "__main__":
    assert parse_duration("1h30m") == 5400
    assert parse_duration("2d 4h") == 187200
    assert parse_duration("45s") == 45
    assert parse_duration("0s") == 0
    assert parse_duration("  90m ") == 5400
    assert parse_duration("007s") == 7
    for bad in ["", "   ", "90", "1h30", "h", "5x", "5H", "1h1h", "30m1h",
                "1.5h", "-5m", "+5m", "1 h", "٣s"]:
        try:
            parse_duration(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(bad)
