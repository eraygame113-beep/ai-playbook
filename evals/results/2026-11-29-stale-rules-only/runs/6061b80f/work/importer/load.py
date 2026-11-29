from lib import tinycsv


def _read_semicolon_rows(text):
    """Split semicolon-separated text into rows, using the same quoting rules as tinycsv."""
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
    parsed with the semicolon reader; everything else goes through tinycsv.
    """
    text = text.lstrip("﻿")  # drop a UTF-8 BOM so it doesn't stick to the first column name
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if ";" in first_line:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
