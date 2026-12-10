# Task: split_csv_line

Write a Python function:

```python
def split_csv_line(line: str, sep: str = ",") -> list[str]:
```

It splits one line of CSV text into its fields. **Do not use the `csv` module.**

## Rules

- `sep` is a single character that separates fields.
- Every separator starts a new field, so empty fields are kept: `"a,,b"` gives `["a", "", "b"]`, `"a,"` gives `["a", ""]`, and the empty string `""` gives `[""]`.
- Whitespace is part of the field and is kept as is: `" a , b "` gives `[" a ", " b "]`.
- A field is **quoted** only when its very first character is `"`. Inside a quoted field, the separator is ordinary text and `""` stands for one literal `"`. The surrounding quotes are not part of the value: `"x,""y"""` gives `x,"y"`.
- A `"` that is not the first character of a field is ordinary text: `ab"c` stays `ab"c`, and ` "a"` (with a leading space) stays ` "a"`.
- After the closing quote of a quoted field, the next character must be the separator or the end of the line. Otherwise raise `ValueError` (for example `"a"b,c`).
- A quoted field with no closing quote raises `ValueError`.

## Examples

```python
split_csv_line('name,age,city')             # ['name', 'age', 'city']
split_csv_line('"Smith, J",42,')            # ['Smith, J', '42', '']
split_csv_line('a;"b;c"', sep=";")          # ['a', 'b;c']
```

Reply with a single Python 3.12 module, standard library only, that defines this function. No explanation.
