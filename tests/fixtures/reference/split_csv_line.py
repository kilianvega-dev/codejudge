# Reference solution written by hand to validate the task's tests. NOT an AI answer.


def split_csv_line(line: str, sep: str = ",") -> list[str]:
    fields, i, n = [], 0, len(line)
    while True:
        if i < n and line[i] == '"':
            value, i = [], i + 1
            while True:
                if i >= n:
                    raise ValueError("unterminated quoted field")
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"':
                        value.append('"')
                        i += 2
                        continue
                    i += 1
                    break
                value.append(line[i])
                i += 1
            if i < n and line[i] != sep:
                raise ValueError("text after closing quote")
            fields.append("".join(value))
        else:
            end = line.find(sep, i)
            end = n if end == -1 else end
            fields.append(line[i:end])
            i = end
        if i >= n:
            return fields
        i += 1  # skip separator
