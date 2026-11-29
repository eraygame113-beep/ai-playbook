from lib import tinycsv


def _parse_semicolon_rows(text):
    """Parse semicolon-separated values, handling quoted fields and escaped quotes."""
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
            elif ch == ';':
                row.append(field)
                field = ""
            else:
                field += ch
            i += 1
        row.append(field)
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    if not text.strip():
        return []

    # Detect semicolons in the header line
    first_line = text.split('\n', 1)[0]
    if ';' in first_line:
        rows = _parse_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)

    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
