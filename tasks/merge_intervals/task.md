# Task: merge_intervals

Write a Python function:

```python
def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
```

It merges overlapping intervals.

## Rules

- Each interval is a tuple `(start, end)` of integers and is **closed**: it includes both ends.
- Intervals that overlap or **touch** are merged: `(1, 3)` and `(3, 5)` become `(1, 5)`. Intervals that only sit next to each other on the integer line are **not** merged: `(1, 2)` and `(3, 4)` stay separate.
- `start == end` is a valid single-point interval.
- The input may be in any order. The result is sorted by start, and every element of the result is a **tuple**, not a list.
- An empty input returns an empty list.
- Do **not** modify the input list.
- If any interval has `start > end`, raise `ValueError`.

## Examples

```python
merge_intervals([(8, 10), (1, 3), (2, 6)])   # [(1, 6), (8, 10)]
merge_intervals([(1, 3), (3, 5)])            # [(1, 5)]
merge_intervals([])                          # []
```

Reply with a single Python 3.12 module, standard library only, that defines this function. No explanation.
