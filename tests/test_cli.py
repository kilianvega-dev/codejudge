import json
import shutil
from pathlib import Path

import pytest

from codejudge.__main__ import main

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def project(tmp_path, monkeypatch):
    shutil.copytree(FIXTURES / "tasks", tmp_path / "tasks")
    shutil.copytree(FIXTURES / "solutions", tmp_path / "solutions")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_run_writes_reports(project):
    assert main(["run", "add", "--timeout", "2"]) == 0
    data = json.loads((project / "reports" / "add.json").read_text(encoding="utf-8"))
    expected = sorted(p.stem for p in (project / "solutions" / "add").glob("*.py"))
    assert [r["model"] for r in data["results"]] == expected
    assert (project / "reports" / "add.md").read_text(encoding="utf-8").startswith("# codejudge report: add")


def test_unknown_task_exits_1(project, capsys):
    assert main(["run", "nope"]) == 1
    assert "nope" in capsys.readouterr().err


def test_no_solutions_exits_1(project, capsys):
    (project / "tasks" / "empty").mkdir()
    (project / "tasks" / "empty" / "test_solution.py").write_text("")
    assert main(["run", "empty"]) == 1
    assert "solutions/empty" in capsys.readouterr().err
