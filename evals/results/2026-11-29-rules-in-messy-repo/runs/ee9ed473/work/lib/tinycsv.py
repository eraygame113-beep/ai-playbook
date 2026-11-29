"""tinycsv: a very small CSV reader (vendored).

Handles quoted fields and doubled quotes inside them.
"""


def read_rows(text, sep=","):
    """Split CSV text into a list of rows (lists of strings).

    sep: the field separator. Default ",".
    """
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row, field, quoted, i = [], "", False, 0
        while i < len(line):
            ch = line[i]
            if quoted:
                if ch == '"' and i + 1 < len(line) and line[i + 1] == '"':
                    field += '"'
                    i += 1
                elif ch == '"':
                    quoted = False
                else:
                    field += ch
            elif ch == '"':
                quoted = True
            elif ch == sep:
                row.append(field)
                field = ""
            else:
                field += ch
            i += 1
        row.append(field)
        rows.append(row)
    return rows
