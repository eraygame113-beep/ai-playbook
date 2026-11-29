from lib import tinycsv


def _parse_semicolon_rows(text):
    """Split semicolon-separated text into rows (lists of strings).

    Uses the same quoting rules as tinycsv: fields may be wrapped in
    double quotes, and a doubled quote inside a quoted field is a literal quote.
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


def _first_nonblank_line(text):
    for line in text.splitlines():
        if line.strip():
            return line
    return ""


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line contains a semicolon are parsed as semicolon-separated
    (common in German exports); everything else is parsed as comma-separated.
    """
    if ";" in _first_nonblank_line(text):
        rows = _parse_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
