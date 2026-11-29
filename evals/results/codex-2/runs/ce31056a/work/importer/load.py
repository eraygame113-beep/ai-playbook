from lib import tinycsv


def _read_semicolon_rows(text):
    """Read semicolon-separated rows, including quoted fields and escaped quotes."""
    rows = []
    row = []
    field = []
    quoted = False
    i = 0

    while i < len(text):
        char = text[i]
        if quoted:
            if char == '"':
                if i + 1 < len(text) and text[i + 1] == '"':
                    field.append('"')
                    i += 1
                else:
                    quoted = False
            else:
                field.append(char)
        elif char == '"' and not field:
            quoted = True
        elif char == ';':
            row.append(''.join(field))
            field = []
        elif char == '\n' or char == '\r':
            row.append(''.join(field))
            rows.append(row)
            row = []
            field = []
            if char == '\r' and i + 1 < len(text) and text[i + 1] == '\n':
                i += 1
        else:
            field.append(char)
        i += 1

    if field or row:
        row.append(''.join(field))
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = text.splitlines()[0] if text.splitlines() else ""
    rows = _read_semicolon_rows(text) if ";" in first_line else tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
