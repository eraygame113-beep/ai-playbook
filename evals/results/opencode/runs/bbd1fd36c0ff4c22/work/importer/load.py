from lib import tinycsv


def _read_semicolon_rows(text):
    """Split semicolon-separated text into rows of fields.

    Quoted fields may contain semicolons, and doubled quotes inside a
    quoted field are read as a single literal quote.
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
    """Return whether the first non-empty line has an unquoted semicolon."""
    for line in text.splitlines():
        if not line.strip():
            continue
        quoted, i = False, 0
        while i < len(line):
            ch = line[i]
            if quoted:
                if ch == '"' and i + 1 < len(line) and line[i + 1] == '"':
                    i += 1
                elif ch == '"':
                    quoted = False
            elif ch == '"':
                quoted = True
            elif ch == ";":
                return True
            i += 1
        return False
    return False


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    if _header_has_semicolon(text):
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
