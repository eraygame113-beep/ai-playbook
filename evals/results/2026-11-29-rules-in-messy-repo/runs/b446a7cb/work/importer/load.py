from lib import tinycsv


def _read_semicolon_rows(text):
    """Split semicolon-separated text into rows (lists of strings).

    Same rules as tinycsv: blank lines are skipped, and a doubled quote inside
    a quoted field is a literal quote. Quoted fields cannot span lines.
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


def _header_has_semicolon(text):
    """True if the first non-blank line has a ';' outside quoted fields."""
    header = next((line for line in text.splitlines() if line.strip()), "")
    in_quotes = False
    for ch in header:
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == ";" and not in_quotes:
            return True
    return False


def _read_rows(text):
    if _header_has_semicolon(text):
        return _read_semicolon_rows(text)
    return tinycsv.read_rows(text)


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = _read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
