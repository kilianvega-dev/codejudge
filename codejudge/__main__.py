"""Command line: python -m codejudge run <task> [--timeout SECONDS]"""

import argparse
import sys
from pathlib import Path

from codejudge.report import to_json, to_markdown
from codejudge.runner import run_solution


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="codejudge", description="Judge AI-written solutions with pytest.")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="evaluate every solution of a task")
    run.add_argument("task", help="folder name under tasks/")
    run.add_argument("--timeout", type=float, default=10.0, help="seconds per solution, including ~1 s of pytest startup (default: 10)")
    args = parser.parse_args(argv)

    task_dir = Path("tasks") / args.task
    if not (task_dir / "test_solution.py").is_file():
        print(f"error: tasks/{args.task}/test_solution.py not found", file=sys.stderr)
        return 1
    solutions = sorted(Path("solutions", args.task).glob("*.py"))
    if not solutions:
        print(f"error: no solutions in solutions/{args.task}/ (add one <model>.py per AI)", file=sys.stderr)
        return 1

    results = []
    for solution in solutions:
        result = run_solution(task_dir, solution, args.timeout)
        results.append(result)
        print(f"{result.model}: {result.status.upper()} "
              f"({result.passed}/{result.total}, {result.duration_s:.2f} s)")

    out = Path("reports")
    out.mkdir(exist_ok=True)
    (out / f"{args.task}.md").write_text(to_markdown(args.task, args.timeout, results), encoding="utf-8")
    (out / f"{args.task}.json").write_text(to_json(args.task, args.timeout, results), encoding="utf-8")
    print(f"Reports: reports/{args.task}.md, reports/{args.task}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
