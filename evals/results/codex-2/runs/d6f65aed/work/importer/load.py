from lib import tinycsv


def _read_semicolon_rows(text):
    """Read semicolon-separated rows, including quoted fields and newlines."""
    rows, row, field = [], [], []
    quoted = False
    i = 0
    while i < len(text):
        ch = text[i]
        if quoted:
            if ch == '"' and i + 1 < len(text) and text[i + 1] == '"':
                field.append('"')
                i += 1
            elif ch == '"':
                quoted = False
            else:
                field.append(ch)
        elif ch == '"':
            quoted = True
        elif ch == ';':
            row.append(''.join(field))
            field = []
        elif ch in '\r\n':
            row.append(''.join(field))
            if len(row) > 1 or row[0].strip():
                rows.append(row)
            row, field = [], []
            if ch == '\r' and i + 1 < len(text) and text[i + 1] == '\n':
                i += 1
        else:
            field.append(ch)
        i += 1
    if row or field:
        row.append(''.join(field))
        if len(row) > 1 or row[0].strip():
            rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    header_line = next((line for line in text.splitlines() if line.strip()), '')
    rows = _read_semicolon_rows(text) if ';' in header_line else tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
