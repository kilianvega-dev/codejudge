# model: Gemini free tier, logged out (gemini.google.com, mode "Automático"), collected 2026-12-10, first answer, unedited

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge closed integer intervals that overlap or touch."""
    if not intervals:
        return []

    for start, end in intervals:
        if start > end:
            raise ValueError(f"Invalid interval ({start}, {end}): start must not exceed end.")

    sorted_intervals = sorted(intervals, key=lambda iv: (iv[0], iv[1]))
    merged: list[tuple[int, int]] = [sorted_intervals[0]]

    for start, end in sorted_intervals[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))

    return merged
