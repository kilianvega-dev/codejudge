# Deliberately buggy fixture (hand-written): ignores quotes entirely.


def split_csv_line(line, sep=","):
    return line.split(sep)
