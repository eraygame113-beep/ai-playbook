from lib import tinycsv


def _read_semicolon_rows(text):
    """Read semicolon-separated rows, including quoted fields."""
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row, field, quoted = [], [], False
        i = 0
        while i < len(line):
            char = line[i]
            if char == '"':
                if quoted and i + 1 < len(line) and line[i + 1] == '"':
                    field.append('"')
                    i += 1
                else:
                    quoted = not quoted
            elif char == ";" and not quoted:
                row.append("".join(field))
                field = []
            else:
                field.append(char)
            i += 1
        row.append("".join(field))
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    lines = text.splitlines()
    header_line = next((line for line in lines if line.strip()), "")
    rows = _read_semicolon_rows(text) if ";" in header_line else tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
