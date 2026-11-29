from lib import tinycsv


def _read_semicolon_rows(text):
    """Split semicolon-separated text into rows, honouring double-quoted fields."""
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


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    German exports use ";" as separator; detect it from the header line.
    """
    header_line = next((l for l in text.splitlines() if l.strip()), "")
    if ";" in header_line:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
