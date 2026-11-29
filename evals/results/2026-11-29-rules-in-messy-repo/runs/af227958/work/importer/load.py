from lib import tinycsv


def _first_line(text):
    """Return the first non-blank line of text, or "" if there is none."""
    for line in text.splitlines():
        if line.strip():
            return line
    return ""


def _read_semicolon_rows(text):
    """Split semicolon-separated text into a list of rows (lists of strings).

    Mirrors tinycsv's quoting rules: quoted fields, and doubled quotes inside them.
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


def _read_rows(text):
    """Use the semicolon parser when the header line contains semicolons, else the comma parser."""
    if ";" in _first_line(text):
        return _read_semicolon_rows(text)
    return tinycsv.read_rows(text)


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = _read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
