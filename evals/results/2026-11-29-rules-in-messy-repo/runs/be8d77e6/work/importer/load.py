from lib import tinycsv


def _read_semicolon_rows(text):
    """Parse semicolon-separated text; supports "quoted;fields" and "" escapes."""
    rows, row, field, quoted = [], [], [], False
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if quoted:
            if c == '"':
                if text[i + 1:i + 2] == '"':
                    field.append('"')
                    i += 1
                else:
                    quoted = False
            else:
                field.append(c)
        elif c == '"':
            quoted = True
        elif c == ';':
            row.append("".join(field))
            field = []
        elif c in "\r\n":
            if c == "\r" and text[i + 1:i + 2] == "\n":
                i += 1
            row.append("".join(field))
            field = []
            rows.append(row)
            row = []
        else:
            field.append(c)
        i += 1
    if field or row:
        row.append("".join(field))
        rows.append(row)
    return [r for r in rows if r != [""]]


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = text.lstrip("﻿").split("\n", 1)[0]
    if ";" in first_line:
        rows = _read_semicolon_rows(text.lstrip("﻿"))
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
