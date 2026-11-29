from lib import tinycsv


def _read_semicolon_rows(text):
    """Split semicolon-separated text into rows of strings.

    Mirrors tinycsv's quoting rules: fields may be wrapped in double quotes,
    and a doubled quote inside a quoted field is a literal quote. Blank lines
    are skipped.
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


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line contains semicolons (common in German exports) are
    parsed with the semicolon reader; everything else uses the comma reader.
    """
    lines = text.splitlines()
    if lines and ";" in lines[0]:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
