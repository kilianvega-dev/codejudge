# codejudge

Give the same programming task to several AI models, run the same pytest suite against each answer, and get a report that shows who failed, on which input, and why.

```
$ python -m codejudge run merge_intervals
model_a: PASSED (16/16, 0.71 s)
model_b: FAILED (11/16, 0.94 s)
Reports: reports/merge_intervals.md, reports/merge_intervals.json
```

## Why

AI-generated code usually looks right. The interesting question is where it stops being right: the empty input, the interval that only touches the next one, the quote inside a quoted CSV field. I built codejudge to answer that with tests instead of impressions, and to practice the part of the job that matters most when reviewing model output: writing tests that catch real mistakes and turning a failure into something another person can reproduce.

## What a report shows

For every model: passed/total tests, run time, and a status (`passed`, `failed`, `timeout`, `crash`). For every failing test, the exact case and a short trace that includes the test's inputs, so you can reproduce it without opening the test file:

````
### `test_merge[nested]`

assert [(1, 3)] == [(1, 10)]

```
test_solution.py:25: in test_merge
    assert result == expected
E   assert [(1, 3)] == [(1, 10)]
        expected   = [(1, 10)]
        intervals  = [(1, 10), (2, 3)]
        result     = [(1, 3)]
```
````

The same data is written as JSON for anything that wants to consume it.

## Quickstart

Requires Python 3.12+ and pytest.

```bash
git clone https://github.com/kilianvega-dev/codejudge.git && cd codejudge
pip install pytest
python -m codejudge run parse_duration           # default timeout: 10 s per solution
python -m codejudge run split_csv_line --timeout 5
```

## Tasks

Each `tasks/<task>/task.md` is the exact prompt every model received. The rules for the tricky cases are written out in the prompt, so a failure means the model didn't follow the spec, not that the test was unfair.

| Task | What it asks | Where it tends to break |
|---|---|---|
| `parse_duration` | `"1h30m"` → `5400` seconds | units out of order or repeated, `"1h30"`, signs and decimals, `\d` matching non-ASCII digits |
| `merge_intervals` | merge overlapping closed intervals | touching vs. adjacent intervals, a nested interval followed by a longer one, mutating the input, lists instead of tuples |
| `split_csv_line` | split one CSV line without the `csv` module | `""` escapes, quotes that are not at the start of a field, text after a closing quote, unterminated quotes |

### Testing the tests

A test suite that passes everything proves nothing. For each task, the project's own test suite checks two things:

- a hand-written reference solution passes all of the task's tests (the tests are correct and solvable);
- a hand-written solution with a typical bug fails them (the tests actually catch something).

Both live in `tests/fixtures/` and are labelled as fixtures. They are never presented as model output.

## How the answers were collected

Same method for every model and task: a new chat with no custom instructions, the full `task.md` pasted as the only message, and the **first answer** saved unchanged as `solutions/<task>/<model>.py`. No retries, no follow-up hints, no fixing obvious mistakes. The only added line is a header comment with the model, where it was used and the date.

## Results

<!-- RESULTS: run `python -m codejudge run <task>` for each task and paste the summary table from each reports/<task>.md here. Add model name, version and the date you collected the answers. -->

_Pending: results from real model answers._

## My take

<!-- KILIAN: your own opinion. What surprised you, which mistakes repeated across models, which failure would have reached production unnoticed, and what you would test next. Write it in your own words. -->

_Pending._

## How it works

```
tasks/<task>/task.md            prompt given to every model
tasks/<task>/test_solution.py   pytest suite, imports from `solution`
solutions/<task>/<model>.py     one model's answer, pasted unchanged
reports/<task>.md|json          generated
```

For each solution, codejudge copies it as `solution.py` into a fresh temporary directory next to the task's tests and runs `python -m pytest --junitxml` there in a separate process with a timeout. Results come from the JUnit XML, parsed with the standard library. A solution that loops forever is killed and marked `timeout`; one that doesn't import (syntax error, wrong function name, `sys.exit()` at import) is marked `crash`; neither stops the other solutions from running.

The only dependency is pytest.

## Safety

**codejudge runs code you did not write, without a sandbox.** Each solution runs in its own process, in a temporary directory, with a time limit, but it has the same permissions as your user: it can read and write files and use the network. Read every solution before you run it, or run codejudge inside a container or VM.

## Running the project's tests

```bash
python -m pytest
```

CI runs the same command on Ubuntu and Windows with Python 3.12.

## Roadmap

- `codejudge fetch <task>`: ask model APIs for answers and write them to `solutions/<task>/<model>.py`. The folder is the contract, so the evaluator would not change.
- Per-test timeouts, so one slow case doesn't hide the results of the others.
