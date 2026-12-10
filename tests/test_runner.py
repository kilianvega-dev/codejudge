from pathlib import Path

from codejudge.runner import run_solution

FIXTURES = Path(__file__).parent / "fixtures"
TASK = FIXTURES / "tasks" / "add"
SOLUTIONS = FIXTURES / "solutions" / "add"


def run(name, timeout=10.0):
    return run_solution(TASK, SOLUTIONS / f"{name}.py", timeout)


def test_correct_passes():
    r = run("fixture_correct")
    assert (r.model, r.status, r.passed, r.failed, r.total) == ("fixture_correct", "passed", 3, 0, 3)
    assert r.failures == [] and r.error is None


def test_wrong_reports_failing_case():
    r = run("fixture_wrong")
    assert (r.status, r.passed, r.failed) == ("failed", 2, 1)
    assert r.failures[0].test == "test_signs[negatives]"
    assert "assert 5 == -5" in r.failures[0].message
    assert "add(-2, -3)" in r.failures[0].trace
    assert "a          = -2" in r.failures[0].trace  # test locals make the case reproducible


def test_timeout_does_not_block():
    r = run("fixture_hangs", timeout=2)
    assert r.status == "timeout"
    assert r.duration_s < 10
    assert "2" in r.error


def test_syntax_error_is_crash():
    r = run("fixture_syntax_error")
    assert r.status == "crash" and "SyntaxError" in r.error


def test_missing_function_is_crash():
    r = run("fixture_missing_function")
    assert r.status == "crash" and "ImportError" in r.error


def test_exit_at_import_is_crash():
    r = run("fixture_exits")
    assert r.status == "crash" and r.error


def test_runs_in_temp_dir():
    r = run("fixture_writes_file")
    assert r.status == "passed"
    assert not (Path.cwd() / "leak.txt").exists()
    assert not (SOLUTIONS / "leak.txt").exists()


def test_silent_exit_still_explains_crash():
    r = run("fixture_os_exit")
    assert r.status == "crash" and "no report" in r.error


def test_ignores_ambient_pytest_options(monkeypatch):
    monkeypatch.setenv("PYTEST_ADDOPTS", "--collect-only")
    r = run("fixture_correct")
    assert (r.status, r.total) == ("passed", 3)
