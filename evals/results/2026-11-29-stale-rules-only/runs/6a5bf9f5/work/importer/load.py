from lib import tinycsv


def _split_semicolon_line(line):
    """Split one line on ';', honouring double-quoted fields and doubled quotes."""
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


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    The delimiter is chosen from the header line: semicolons (common in German
    exports) use the semicolon parser, anything else uses the comma parser.
    """
    lines = text.splitlines()
    header_line = lines[0] if lines else ""
    if ";" in header_line:
        rows = read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    if not rows:
        return []
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
