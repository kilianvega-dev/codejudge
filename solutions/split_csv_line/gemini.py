# model: Gemini free tier, logged out (gemini.google.com, mode "Automático"), collected 2026-12-10, first answer, unedited

def split_csv_line(line: str, sep: str = ",") -> list[str]:
    if len(sep) != 1:
        raise ValueError("sep must be a single character")

    fields: list[str] = []
    n = len(line)
    i = 0

    while True:
        buf: list[str] = []
        if i < n and line[i] == '"':
            i += 1
            closed = False
            while i < n:
                ch = line[i]
                if ch == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        buf.append('"')
                        i += 2
                    else:
                        i += 1
                        closed = True
                        break
                else:
                    buf.append(ch)
                    i += 1

            if not closed:
                raise ValueError("unclosed quoted field")

            fields.append("".join(buf))
            if i == n:
                return fields
            if line[i] != sep:
                raise ValueError("unexpected character after closing quote")
            i += 1
            if i == n:
                fields.append("")
                return fields
        else:
            while i < n and line[i] != sep:
                buf.append(line[i])
                i += 1

            fields.append("".join(buf))
            if i == n:
                return fields
            i += 1
            if i == n:
                fields.append("")
                return fields
