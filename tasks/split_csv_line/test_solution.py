import ast
from pathlib import Path

import pytest

from solution import split_csv_line

CASES = {
    "plain": ('name,age,city', ["name", "age", "city"]),
    "example-quoted-comma": ('"Smith, J",42,', ["Smith, J", "42", ""]),
    "empty-line": ('', [""]),
    "only-separator": (',', ["", ""]),
    "empty-middle": ('a,,b', ["a", "", "b"]),
    "trailing-separator": ('a,', ["a", ""]),
    "keeps-whitespace": (' a , b ', [" a ", " b "]),
    "escaped-quotes": ('"x,""y"""', ['x,"y"']),
    "only-escaped-quote": ('""""', ['"']),
    "quoted-empty": ('"",x', ["", "x"]),
    "quote-mid-field-is-text": ('ab"c,d', ['ab"c', "d"]),
    "space-before-quote-is-text": (' "a",b', [' "a"', "b"]),
    "quoted-last-field": ('a,"b"', ["a", "b"]),
}


@pytest.mark.parametrize("line, expected", CASES.values(), ids=CASES.keys())
def test_split(line, expected):
    assert split_csv_line(line) == expected


def test_custom_separator():
    assert split_csv_line('a;"b;c";d,e', sep=";") == ["a", "b;c", "d,e"]


@pytest.mark.parametrize("line", ['"a"b,c', '"abc', 'x,"never closed'], ids=["text-after-closing-quote", "unterminated", "unterminated-last-field"])
def test_malformed_raises(line):
    with pytest.raises(ValueError):
        split_csv_line(line)


def test_does_not_use_csv_module():
    tree = ast.parse(Path(__file__).with_name("solution.py").read_text(encoding="utf-8"))
    imported = {alias.name.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
    imported |= {(node.module or "").split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
    assert "csv" not in imported
