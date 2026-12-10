import pytest

from solution import parse_duration

VALID = {
    "hours-minutes": ("1h30m", 5400),
    "days-hours-spaced": ("2d 4h", 187200),
    "seconds-only": ("45s", 45),
    "all-units": ("1d1h1m1s", 90061),
    "zero": ("0s", 0),
    "over-natural-range": ("90m", 5400),
    "leading-zeros": ("05m", 300),
    "outer-whitespace": ("  1h  ", 3600),
    "skip-middle-units": ("1d5s", 86405),
}

INVALID = {
    "empty": "",
    "blank": "   ",
    "number-without-unit": "90",
    "trailing-number": "1h30",
    "unit-without-number": "h",
    "unknown-unit": "5x",
    "uppercase-unit": "5H",
    "repeated-unit": "1h1h",
    "out-of-order": "30m1h",
    "decimal": "1.5h",
    "negative": "-5m",
    "plus-sign": "+5m",
    "space-inside-group": "1 h",
    "non-ascii-digit": "\u0661h",  # ARABIC-INDIC DIGIT ONE: matches regex \d and int() accepts it
}


@pytest.mark.parametrize("text, expected", VALID.values(), ids=VALID.keys())
def test_valid(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize("text", INVALID.values(), ids=INVALID.keys())
def test_invalid_raises_value_error(text):
    with pytest.raises(ValueError):
        parse_duration(text)
