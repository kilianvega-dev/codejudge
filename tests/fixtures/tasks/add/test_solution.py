import pytest

from solution import add


def test_small():
    assert add(1, 2) == 3


def test_zero():
    assert add(0, 0) == 0


@pytest.mark.parametrize("a, b, expected", [(-2, -3, -5)], ids=["negatives"])
def test_signs(a, b, expected):
    assert add(a, b) == expected
