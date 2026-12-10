"""Turn evaluation results into Markdown and JSON reports."""

import json
from dataclasses import asdict

from codejudge.runner import Result

ICONS = {"passed": "✅", "failed": "❌", "timeout": "⏱", "crash": "💥"}


def _sorted(results: list[Result]) -> list[Result]:
    return sorted(results, key=lambda r: r.model)


def to_json(task: str, timeout: float, results: list[Result]) -> str:
    rows = [asdict(r) | {"total": r.total} for r in _sorted(results)]
    return json.dumps({"task": task, "timeout_s": timeout, "results": rows}, indent=2, ensure_ascii=False)


def to_markdown(task: str, timeout: float, results: list[Result]) -> str:
    results = _sorted(results)
    lines = [
        f"# codejudge report: {task}",
        "",
        f"Each solution ran in its own pytest process with a {timeout:g} s timeout.",
        "",
        "| Model | Result | Passed | Time |",
        "|---|---|---|---|",
    ]
    lines += [
        f"| {r.model} | {ICONS[r.status]} {r.status} | {r.passed}/{r.total} | {r.duration_s:.2f} s |"
        for r in results
    ]
    for r in results:
        if r.status == "passed":
            continue
        lines += ["", f"## {r.model}", ""]
        if r.error:
            lines += ["```", r.error, "```"]
        for f in r.failures:
            lines += [f"### `{f.test}`", "", f.message.splitlines()[0] if f.message else "", "",
                      "```", f.trace, "```", ""]
    return "\n".join(lines).rstrip() + "\n"
