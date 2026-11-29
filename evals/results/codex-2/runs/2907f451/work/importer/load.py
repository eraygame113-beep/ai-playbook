from lib import tinycsv


def _read_semicolon_rows(text):
    """Read semicolon-separated rows, including quoted and escaped fields."""
    rows = []
    row = []
    field = []
    quoted = False
    at_row_start = True
    i = 0

    while i < len(text):
        ch = text[i]
        if quoted:
            if ch == '"':
                if i + 1 < len(text) and text[i + 1] == '"':
                    field.append('"')
                    i += 1
                else:
                    quoted = False
            else:
                field.append(ch)
                if ch not in "\r\n":
                    at_row_start = False
        elif ch == '"':
            quoted = True
            at_row_start = False
        elif ch == ';':
            row.append(''.join(field))
            field = []
            at_row_start = False
        elif ch in "\r\n":
            # Match tinycsv's treatment of empty physical lines.
            if not (at_row_start and not row and not field):
                row.append(''.join(field))
                rows.append(row)
            row = []
            field = []
            at_row_start = True
            if ch == '\r' and i + 1 < len(text) and text[i + 1] == '\n':
                i += 1
        else:
            field.append(ch)
            at_row_start = False
        i += 1

    if not (at_row_start and not row and not field):
        row.append(''.join(field))
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = text.splitlines()[0] if text.splitlines() else ""
    rows = _read_semicolon_rows(text) if ";" in first_line else tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
