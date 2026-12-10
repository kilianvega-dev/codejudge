import pytest

from solution import merge_intervals

CASES = {
    "example-unsorted": ([(8, 10), (1, 3), (2, 6)], [(1, 6), (8, 10)]),
    "touching-merge": ([(1, 3), (3, 5)], [(1, 5)]),
    "adjacent-integers-stay-apart": ([(1, 2), (3, 4)], [(1, 2), (3, 4)]),
    "empty": ([], []),
    "single": ([(4, 7)], [(4, 7)]),
    "nested": ([(1, 10), (2, 3)], [(1, 10)]),
    "nested-then-extends": ([(1, 10), (2, 3), (4, 12)], [(1, 12)]),
    "chain": ([(1, 4), (2, 5), (5, 6)], [(1, 6)]),
    "point-inside": ([(1, 5), (3, 3)], [(1, 5)]),
    "point-touching": ([(5, 5), (1, 5)], [(1, 5)]),
    "duplicates": ([(2, 4), (2, 4)], [(2, 4)]),
    "negatives": ([(-5, -1), (-2, 0), (3, 4)], [(-5, 0), (3, 4)]),
    "same-start-shorter-first": ([(1, 2), (1, 9)], [(1, 9)]),
}


@pytest.mark.parametrize("intervals, expected", CASES.values(), ids=CASES.keys())
def test_merge(intervals, expected):
    result = merge_intervals(intervals)
    assert result == expected
    assert all(type(item) is tuple for item in result)


def test_does_not_modify_input():
    intervals = [(8, 10), (1, 3), (2, 6)]
    merge_intervals(intervals)
    assert intervals == [(8, 10), (1, 3), (2, 6)]


@pytest.mark.parametrize("intervals", [[(5, 1)], [(1, 3), (9, 2)]], ids=["only-bad", "bad-among-good"])
def test_start_after_end_raises(intervals):
    with pytest.raises(ValueError):
        merge_intervals(intervals)
