# model: ChatGPT free tier, logged out (chatgpt.com, model not shown), collected 2026-12-10, first answer, unedited

import re


def parse_duration(text: str) -> int:
    if not isinstance(text, str):
        raise ValueError("Invalid duration")

    pattern = re.compile(r"([0-9]+)([dhms])")
    units = {"d": 86400, "h": 3600, "m": 60, "s": 1}

    text = text.strip()
    if not text:
        raise ValueError("Invalid duration")

    total = 0
    last_order = -1

    for match in pattern.finditer(text):
        if match.start() != 0 and text[:match.start()].strip():
            raise ValueError("Invalid duration")

        number, unit = match.groups()
        order = "dhms".index(unit)

        if order <= last_order:
            raise ValueError("Invalid duration")

        total += int(number) * units[unit]
        last_order = order

        text = text[match.end():].lstrip()

    if text:
        raise ValueError("Invalid duration")

    return total
