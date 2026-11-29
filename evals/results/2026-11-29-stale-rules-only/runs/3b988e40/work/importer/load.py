from lib import tinycsv


def _parse_semicolon_rows(text):
    """Split semicolon-separated text into rows (lists of strings).

    Quoting follows the same rules as tinycsv: a field may be wrapped in
    double quotes, and a doubled quote inside a quoted field is a literal quote.
    Blank lines are skipped. Commas are ordinary characters here, so decimal
    commas such as 12,5 stay intact.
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
    """Parse uploaded text, choosing the separator from the header line."""
    header_line = next((ln for ln in text.splitlines() if ln.strip()), "")
    if ";" in header_line:
        return _parse_semicolon_rows(text)
    return tinycsv.read_rows(text)


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = _read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
