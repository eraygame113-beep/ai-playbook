from lib import tinycsv


def _split_semicolon_line(line):
    """Split one semicolon-separated line into fields.

    Handles double-quoted fields and doubled quotes inside them, the same
    quoting rules tinycsv uses for commas.
    """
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


def _read_semicolon_rows(text):
    """Split semicolon-separated text into a list of rows, skipping blank lines."""
    return [_split_semicolon_line(line) for line in text.splitlines() if line.strip()]


def _header_has_semicolon(text):
    """True if the first non-blank line (the header) contains a semicolon."""
    for line in text.splitlines():
        if line.strip():
            return ";" in line
    return False


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line contains semicolons (common in German exports)
    are parsed with ";" as the separator; everything else uses ",".
    """
    if _header_has_semicolon(text):
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
