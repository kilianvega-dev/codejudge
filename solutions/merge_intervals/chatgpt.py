# model: ChatGPT free tier, logged out (chatgpt.com, model not shown), collected 2026-12-10, first answer, unedited

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []

    for start, end in intervals:
        if start > end:
            raise ValueError(f"Invalid interval: ({start}, {end})")

    sorted_intervals = sorted(intervals)
    merged: list[tuple[int, int]] = []

    current_start, current_end = sorted_intervals[0]

    for start, end in sorted_intervals[1:]:
        if start <= current_end:
            current_end = max(current_end, end)
        else:
            merged.append((current_start, current_end))
            current_start, current_end = start, end

    merged.append((current_start, current_end))
    return merged
