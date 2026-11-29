from lib import tinycsv


def _read_semicolon_rows(text):
    """Parse semicolon-delimited rows, including quoted fields."""
    rows = []
    row = []
    field = []
    in_quotes = False
    index = 0

    while index < len(text):
        char = text[index]

        if in_quotes:
            if char == '"':
                if index + 1 < len(text) and text[index + 1] == '"':
                    field.append('"')
                    index += 1
                else:
                    in_quotes = False
            else:
                field.append(char)
        elif char == '"' and not field:
            in_quotes = True
        elif char == ';':
            row.append(''.join(field))
            field = []
        elif char == '\n' or char == '\r':
            row.append(''.join(field))
            rows.append(row)
            row = []
            field = []
            if char == '\r' and index + 1 < len(text) and text[index + 1] == '\n':
                index += 1
        else:
            field.append(char)

        index += 1

    if field or row or (text and text[-1] not in '\r\n'):
        row.append(''.join(field))
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = text.splitlines()[0] if text.splitlines() else ""
    rows = _read_semicolon_rows(text) if ";" in first_line else tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
