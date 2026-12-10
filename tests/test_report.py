import json

from codejudge.report import to_json, to_markdown
from codejudge.runner import Failure, Result

RESULTS = [
    Result("fixture_wrong", "failed", 2, 1, 0.42,
           [Failure("test_signs[negatives]", "assert 5 == -5", "E   assert 5 == -5")]),
    Result("fixture_correct", "passed", 3, 0, 0.3),
    Result("fixture_syntax_error", "crash", duration_s=0.2, error="SyntaxError: expected ':'"),
]


def test_json_roundtrip():
    data = json.loads(to_json("add", 10.0, RESULTS))
    assert data["task"] == "add" and data["timeout_s"] == 10.0
    first = data["results"][0]
    assert first["model"] == "fixture_correct"  # sorted by model
    assert first["status"] == "passed" and first["total"] == 3


def test_markdown_table_and_failure():
    md = to_markdown("add", 10.0, RESULTS)
    assert md.startswith("# codejudge report: add")
    assert "| fixture_correct | ✅ passed | 3/3 | 0.30 s |" in md
    assert "| fixture_wrong | ❌ failed | 2/3 | 0.42 s |" in md
    assert "### `test_signs[negatives]`" in md
    assert "E   assert 5 == -5" in md
    assert "## fixture_correct" not in md  # passing models get no detail section


def test_markdown_crash_shows_error():
    md = to_markdown("add", 10.0, RESULTS)
    assert "| fixture_syntax_error | 💥 crash | 0/0 |" in md
    assert "## fixture_syntax_error" in md and "SyntaxError: expected ':'" in md
