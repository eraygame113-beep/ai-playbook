from lib import tinycsv


def _read_semicolon_rows(text):
    """Minimal ';' parser: supports "quoted;fields", "" escapes and newlines inside quotes."""
    rows, row, field, quoted, i = [], [], [], False, 0
    while i < len(text):
        c = text[i]
        if quoted:
            if c == '"' and text[i + 1:i + 2] == '"':
                field.append('"')
                i += 1
            elif c == '"':
                quoted = False
            else:
                field.append(c)
        elif c == '"':
            quoted = True
        elif c == ';':
            row.append(''.join(field))
            field = []
        elif c in '\r\n':
            if c == '\r' and text[i + 1:i + 2] == '\n':
                i += 1
            row.append(''.join(field))
            field = []
            rows.append(row)
            row = []
        else:
            field.append(c)
        i += 1
    if field or row:
        row.append(''.join(field))
        rows.append(row)
    return [r for r in rows if r != ['']]


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    text = text.lstrip('﻿')
    first_line = text.split('\n', 1)[0]
    if ';' in first_line:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
