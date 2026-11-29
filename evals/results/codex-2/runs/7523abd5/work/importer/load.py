from lib import tinycsv


def _read_semicolon_rows(text):
    """Parse semicolon-separated rows, including quoted and escaped quotes."""
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row, field, quoted = [], "", False
        i = 0
        while i < len(line):
            char = line[i]
            if quoted:
                if char == '"' and i + 1 < len(line) and line[i + 1] == '"':
                    field += '"'
                    i += 1
                elif char == '"':
                    quoted = False
                else:
                    field += char
            elif char == '"':
                quoted = True
            elif char == ";":
                row.append(field)
                field = ""
            else:
                field += char
            i += 1
        row.append(field)
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if ";" in first_line:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
