from lib import tinycsv


def _read_semicolon_rows(text):
    """Parse semicolon-separated text, supporting double-quoted fields.

    Quoted fields may contain semicolons, newlines and "" (an escaped quote).
    Blank lines are skipped.
    """
    rows, row, field = [], [], []
    in_quotes = False
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if in_quotes:
            if ch == '"':
                if i + 1 < n and text[i + 1] == '"':
                    field.append('"')
                    i += 1
                else:
                    in_quotes = False
            else:
                field.append(ch)
        elif ch == '"':
            in_quotes = True
        elif ch == ";":
            row.append("".join(field))
            field = []
        elif ch in "\r\n":
            if ch == "\r" and i + 1 < n and text[i + 1] == "\n":
                i += 1
            row.append("".join(field))
            field = []
            if row != [""]:
                rows.append(row)
            row = []
        else:
            field.append(ch)
        i += 1
    if field or row:
        row.append("".join(field))
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    if text.startswith("﻿"):
        text = text[1:]
    header_line = text.splitlines()[0] if text.strip() else ""
    if ";" in header_line:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
