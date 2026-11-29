from lib import tinycsv


def _read_semicolon_rows(text):
    """Read semicolon-separated rows, including quoted multiline fields."""
    rows, row, field = [], [], []
    quoted = False
    has_quotes = False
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
        elif char == '"':
            quoted = True
            has_quotes = True
        elif char == ';':
            row.append(''.join(field))
            field = []
        elif char in '\r\n':
            if row or has_quotes or ''.join(field).strip():
                row.append(''.join(field))
                rows.append(row)
            row, field = [], []
            has_quotes = False
            if char == '\r' and i + 1 < len(text) and text[i + 1] == '\n':
                i += 1
        else:
            field.append(char)
        i += 1
    if row or has_quotes or ''.join(field).strip():
        row.append(''.join(field))
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    header_line = next((line for line in text.splitlines() if line.strip()), '')
    rows = _read_semicolon_rows(text) if ';' in header_line else tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
