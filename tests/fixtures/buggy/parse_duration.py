# Deliberately buggy fixture (hand-written): ignores order, repeats and leftovers.
import re

UNITS = {"d": 86400, "h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    groups = re.findall(r"(\d+)([dhms])", text)
    if not groups:
        raise ValueError(text)
    return sum(int(n) * UNITS[u] for n, u in groups)
