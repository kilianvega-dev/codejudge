# model: Claude Sonnet 5.5 via a Claude Code subagent (fresh context, no tools used; not the claude.ai chat), collected 2026-12-10, first answer, unedited

def split_csv_line(line: str, sep: str = ",") -> list[str]:
    fields = []
    i, n = 0, len(line)
    while True:
        if i < n and line[i] == '"':
            i += 1
            buf = []
            while True:
                j = line.find('"', i)
                if j < 0:
                    raise ValueError("unterminated quoted field")
                buf.append(line[i:j])
                if line[j + 1:j + 2] == '"':
                    buf.append('"')
                    i = j + 2
                else:
                    i = j + 1
                    break
            if i < n and line[i] != sep:
                raise ValueError("unexpected character after closing quote")
            fields.append("".join(buf))
        else:
            j = line.find(sep, i)
            if j < 0:
                fields.append(line[i:])
                return fields
            fields.append(line[i:j])
            i = j
        if i >= n:
            return fields
        i += 1  # skip separator
        if i >= n:
            fields.append("")
            return fields
