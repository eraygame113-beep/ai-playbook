from lib import tinycsv

BOM = chr(0xFEFF)


def _read_semicolon_rows(text):
    """Quote-aware parser for ';'-separated text ("" escapes a quote, newlines allowed in quotes)."""
    rows, row, field = [], [], []
    in_quotes = False
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if in_quotes:
            if c == '"':
                if text[i + 1:i + 2] == '"':
                    field.append('"')
                    i += 1
                else:
                    in_quotes = False
            else:
                field.append(c)
        elif c == '"':
            in_quotes = True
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
    text = text.lstrip(BOM)
    if ';' in text.split('\n', 1)[0]:
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
