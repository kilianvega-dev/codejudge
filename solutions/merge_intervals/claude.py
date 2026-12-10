# model: Claude Sonnet 5.5 via a Claude Code subagent (fresh context, no tools used; not the claude.ai chat), collected 2026-12-10, first answer, unedited

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    for s, e in intervals:
        if s > e:
            raise ValueError(f"invalid interval: {(s, e)}")
    merged: list[tuple[int, int]] = []
    for s, e in sorted((s, e) for s, e in intervals):
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


if __name__ == "__main__":
    assert merge_intervals([(8, 10), (1, 3), (2, 6)]) == [(1, 6), (8, 10)]
    assert merge_intervals([(1, 3), (3, 5)]) == [(1, 5)]
    assert merge_intervals([(1, 2), (3, 4)]) == [(1, 2), (3, 4)]
    assert merge_intervals([(5, 5)]) == [(5, 5)]
    assert merge_intervals([]) == []
    try:
        merge_intervals([(3, 1)])
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
