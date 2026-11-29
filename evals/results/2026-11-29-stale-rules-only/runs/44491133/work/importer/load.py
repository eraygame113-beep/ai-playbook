from lib import tinycsv


def _read_semicolon_rows(text, delimiter=";"):
    """Parse delimiter-separated text, supporting "quoted" fields with
    embedded delimiters, newlines and doubled quotes ("")."""
    rows, row, field = [], [], []
    in_quotes = False
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if in_quotes:
            if c == '"':
                if i + 1 < n and text[i + 1] == '"':
                    field.append('"')
                    i += 1
                else:
                    in_quotes = False
            else:
                field.append(c)
        elif c == '"':
            in_quotes = True
        elif c == delimiter:
            row.append("".join(field))
            field = []
        elif c in "\r\n":
            if c == "\r" and i + 1 < n and text[i + 1] == "\n":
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
    text = text.lstrip("﻿")
    header_line = text.splitlines()[0] if text.strip() else ""
    if ";" in header_line:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
