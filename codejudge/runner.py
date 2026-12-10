"""Run one solution against a task's tests in a separate pytest process."""

import os
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

TRACE_LINES = 15
MESSAGE_CHARS = 200


@dataclass
class Failure:
    test: str
    message: str
    trace: str


@dataclass
class Result:
    model: str
    status: str  # "passed" | "failed" | "timeout" | "crash"
    passed: int = 0
    failed: int = 0
    duration_s: float = 0.0
    failures: list[Failure] = field(default_factory=list)
    error: str | None = None

    @property
    def total(self) -> int:
        return self.passed + self.failed


def _tail(text: str, lines: int = TRACE_LINES) -> str:
    return "\n".join(text.strip().splitlines()[-lines:])


def run_solution(task_dir: Path, solution: Path, timeout: float = 10.0) -> Result:
    model = solution.stem
    with tempfile.TemporaryDirectory(prefix="codejudge-") as tmp:
        work = Path(tmp)
        shutil.copy(task_dir / "test_solution.py", work / "test_solution.py")
        shutil.copy(solution, work / "solution.py")
        # Empty config + clean env: results must not depend on ini files, PYTEST_ADDOPTS or plugins on this machine.
        (work / "pytest.ini").write_text("[pytest]\n")
        env = {k: v for k, v in os.environ.items() if k != "PYTEST_ADDOPTS"} | {"PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}
        xml_path = work / "report.xml"
        cmd = [
            sys.executable, "-m", "pytest", "-q", "--tb=short",
            "--showlocals", "-p", "no:cacheprovider", "--rootdir", str(work),
            "--junitxml", str(xml_path),
        ]
        start = time.perf_counter()
        try:
            proc = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return Result(model, "timeout", duration_s=round(timeout, 2),
                          error=f"Timed out after {timeout:g} s (infinite loop or too slow).")
        duration = round(time.perf_counter() - start, 2)
        output = _tail(proc.stdout + "\n" + proc.stderr)

        if proc.returncode not in (0, 1) or not xml_path.exists():
            return Result(model, "crash", duration_s=duration, error=_collection_error(xml_path) or output
                          or f"pytest exited with code {proc.returncode} and wrote no report.")

        passed, failures = _parse_junit(xml_path)
        status = "passed" if proc.returncode == 0 else "failed"
        return Result(model, status, passed, len(failures), duration, failures)


def _parse_junit(xml_path: Path) -> tuple[int, list[Failure]]:
    passed, failures = 0, []
    for case in ET.parse(xml_path).iter("testcase"):
        bad = case.find("failure")
        if bad is None:
            bad = case.find("error")
        if bad is None:
            if case.find("skipped") is None:
                passed += 1
            continue
        message = (bad.get("message") or "").strip()[:MESSAGE_CHARS]
        failures.append(Failure(case.get("name", "?"), message, _tail(bad.text or "")))
    return passed, failures


def _collection_error(xml_path: Path) -> str | None:
    if not xml_path.exists():
        return None
    error = ET.parse(xml_path).find(".//error")
    return _tail(error.text or "") if error is not None else None
