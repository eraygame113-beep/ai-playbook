from lib import tinycsv


def _split_row(line, sep):
    """Split one line into fields, honouring double-quoted fields and "" escapes."""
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
        elif ch == sep:
            row.append(field)
            field = ""
        else:
            field += ch
        i += 1
    row.append(field)
    return row


def read_semicolon_rows(text):
    """Split semicolon-separated text into a list of rows (lists of strings).

    Blank lines are skipped, matching tinycsv.read_rows.
    """
    return [_split_row(line, ";") for line in text.splitlines() if line.strip()]


def read_rows(text):
    """Read rows using ';' when the header line contains semicolons, else ','."""
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if ";" in first_line:
        return read_semicolon_rows(text)
    return tinycsv.read_rows(text)


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
