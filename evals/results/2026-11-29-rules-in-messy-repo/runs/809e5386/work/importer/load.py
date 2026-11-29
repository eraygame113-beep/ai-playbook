from lib import tinycsv


def _parse_semicolon_rows(text):
    """Split semicolon-separated text into rows of strings.

    Supports double-quoted fields with doubled quotes ("") inside them,
    the same quoting rules as tinycsv. Blank lines are skipped.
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
            elif ch == ";":
                row.append(field)
                field = ""
            else:
                field += ch
            i += 1
        row.append(field)
        rows.append(row)
    return rows


def _read_rows(text):
    """Pick the separator from the header line: ';' if present, otherwise ','."""
    lines = [line for line in text.splitlines() if line.strip()]
    if lines and ";" in lines[0]:
        return _parse_semicolon_rows(text)
    return tinycsv.read_rows(text)


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = _read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
