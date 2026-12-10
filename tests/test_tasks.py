"""Each real task's tests must pass against a reference solution: proves the tests are right and solvable."""

from pathlib import Path

import pytest

from codejudge.runner import run_solution

ROOT = Path(__file__).parent.parent
REFERENCE = Path(__file__).parent / "fixtures" / "reference"
TASKS = sorted(p.name for p in (ROOT / "tasks").iterdir() if p.is_dir())


def test_three_tasks():
    assert TASKS == ["merge_intervals", "parse_duration", "split_csv_line"]


@pytest.mark.parametrize("task", TASKS)
def test_reference_passes(task):
    result = run_solution(ROOT / "tasks" / task, REFERENCE / f"{task}.py")
    assert result.status == "passed", result.failures or result.error
    assert result.total >= 10
    assert (ROOT / "tasks" / task / "task.md").is_file()


@pytest.mark.parametrize("task", TASKS)
def test_known_bug_is_caught(task):
    buggy = Path(__file__).parent / "fixtures" / "buggy" / f"{task}.py"
    result = run_solution(ROOT / "tasks" / task, buggy)
    assert result.status == "failed" and result.failed >= 1
