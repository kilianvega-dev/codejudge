# Task: parse_duration

Write a Python function:

```python
def parse_duration(text: str) -> int:
```

It converts a human duration like `"1h30m"` into a number of **seconds**.

## Rules

- A duration is one or more groups of `<number><unit>`.
- Units: `d` (day = 86400 s), `h` (3600 s), `m` (60 s), `s` (1 s). Lowercase only.
- Each unit may appear **at most once**, and units must appear in the order `d`, `h`, `m`, `s` (`"1h30m"` is valid, `"30m1h"` is not).
- The number is one or more ASCII digits `0-9` (no sign, no decimal point). Leading zeros are allowed. A number may exceed its unit's natural range: `"90m"` is 5400.
- No space between a number and its unit. Spaces between groups are allowed (`"1h 30m"`), and leading/trailing whitespace is ignored.
- `"0s"` is valid and returns `0`.
- Raise `ValueError` for anything else, including: an empty or blank string, a number without a unit (`"90"`, `"1h30"`), a unit without a number (`"h"`), an unknown or uppercase unit (`"5x"`, `"5H"`), a repeated unit, units out of order, a decimal (`"1.5h"`) or a sign (`"-5m"`, `"+5m"`).

## Examples

```python
parse_duration("1h30m")    # 5400
parse_duration("2d 4h")    # 187200
parse_duration("45s")      # 45
```

Reply with a single Python 3.12 module, standard library only, that defines this function. No explanation.
