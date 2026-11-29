from lib import tinycsv


def _split_semicolon_line(line):
    """Split one semicolon-separated line, honoring double-quoted fields."""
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
    return row


def read_semicolon_rows(text):
    """Split semicolon-separated text into a list of rows (lists of strings)."""
    return [_split_semicolon_line(line) for line in text.splitlines() if line.strip()]


def _read_rows(text):
    """Pick the parser from the header line: semicolons mean German-style files."""
    header_line = next((line for line in text.splitlines() if line.strip()), "")
    if ";" in header_line:
        return read_semicolon_rows(text)
    return tinycsv.read_rows(text)


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = _read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
