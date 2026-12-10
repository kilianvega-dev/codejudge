# codejudge report: parse_duration

Each solution ran in its own pytest process with a 10 s timeout.

| Model | Result | Passed | Time |
|---|---|---|---|
| chatgpt | ❌ failed | 19/23 | 1.11 s |
| claude | ✅ passed | 23/23 | 0.95 s |
| gemini | ❌ failed | 20/23 | 1.08 s |

## chatgpt

### `test_valid[hours-minutes]`

ValueError: Invalid duration

```
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 5400
        text       = '1h30m'
solution.py:22: in parse_duration
    raise ValueError("Invalid duration")
E   ValueError: Invalid duration
        last_order = 1
        match      = <re.Match object; span=(2, 5), match='30m'>
        number     = '1'
        order      = 1
        pattern    = re.compile('([0-9]+)([dhms])')
        text       = '30m'
        total      = 3600
        unit       = 'h'
        units      = {'d': 86400, 'h': 3600, 'm': 60, 's': 1}
```

### `test_valid[days-hours-spaced]`

ValueError: Invalid duration

```
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 187200
        text       = '2d 4h'
solution.py:22: in parse_duration
    raise ValueError("Invalid duration")
E   ValueError: Invalid duration
        last_order = 0
        match      = <re.Match object; span=(3, 5), match='4h'>
        number     = '2'
        order      = 0
        pattern    = re.compile('([0-9]+)([dhms])')
        text       = '4h'
        total      = 172800
        unit       = 'd'
        units      = {'d': 86400, 'h': 3600, 'm': 60, 's': 1}
```

### `test_valid[all-units]`

ValueError: Invalid duration

```
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 90061
        text       = '1d1h1m1s'
solution.py:22: in parse_duration
    raise ValueError("Invalid duration")
E   ValueError: Invalid duration
        last_order = 0
        match      = <re.Match object; span=(2, 4), match='1h'>
        number     = '1'
        order      = 0
        pattern    = re.compile('([0-9]+)([dhms])')
        text       = '1h1m1s'
        total      = 86400
        unit       = 'd'
        units      = {'d': 86400, 'h': 3600, 'm': 60, 's': 1}
```

### `test_valid[skip-middle-units]`

ValueError: Invalid duration

```
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 86405
        text       = '1d5s'
solution.py:22: in parse_duration
    raise ValueError("Invalid duration")
E   ValueError: Invalid duration
        last_order = 0
        match      = <re.Match object; span=(2, 4), match='5s'>
        number     = '1'
        order      = 0
        pattern    = re.compile('([0-9]+)([dhms])')
        text       = '5s'
        total      = 86400
        unit       = 'd'
        units      = {'d': 86400, 'h': 3600, 'm': 60, 's': 1}
```


## gemini

### `test_valid[hours-minutes]`

ValueError: Invalid duration: '1h30m'

```
test_solution.py:37: in test_valid
    assert parse_duration(text) == expected
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 5400
        text       = '1h30m'
solution.py:28: in parse_duration
    raise ValueError(f"Invalid duration: {text!r}")
E   ValueError: Invalid duration: '1h30m'
        text       = '1h30m'
```

### `test_valid[all-units]`

ValueError: Invalid duration: '1d1h1m1s'

```
test_solution.py:37: in test_valid
    assert parse_duration(text) == expected
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 90061
        text       = '1d1h1m1s'
solution.py:28: in parse_duration
    raise ValueError(f"Invalid duration: {text!r}")
E   ValueError: Invalid duration: '1d1h1m1s'
        text       = '1d1h1m1s'
```

### `test_valid[skip-middle-units]`

ValueError: Invalid duration: '1d5s'

```
test_solution.py:37: in test_valid
    assert parse_duration(text) == expected
           ^^^^^^^^^^^^^^^^^^^^
        expected   = 86405
        text       = '1d5s'
solution.py:28: in parse_duration
    raise ValueError(f"Invalid duration: {text!r}")
E   ValueError: Invalid duration: '1d5s'
        text       = '1d5s'
```
