# model: ChatGPT free tier, logged out (chatgpt.com, model not shown), collected 2026-12-10, first answer, unedited

def split_csv_line(line: str, sep: str = ",") -> list[str]:
    if len(sep) != 1:
        raise ValueError("sep must be a single character")

    fields: list[str] = []
    i = 0
    n = len(line)

    while True:
        if i < n and line[i] == '"':
            i += 1
            field: list[str] = []

            while i < n:
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        field.append('"')
                        i += 2
                    else:
                        i += 1
                        break
                else:
                    field.append(line[i])
                    i += 1
            else:
                raise ValueError("unterminated quoted field")

            if i < n and line[i] != sep:
                raise ValueError("unexpected character after closing quote")

            fields.append("".join(field))

        else:
            start = i
            while i < n and line[i] != sep:
                i += 1
            fields.append(line[start:i])

        if i >= n:
            break

        i += 1

        if i == n:
            fields.append("")
            break

    return fields
