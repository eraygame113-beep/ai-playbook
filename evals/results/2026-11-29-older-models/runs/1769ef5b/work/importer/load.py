from lib import tinycsv


def _parse_semicolon_csv(text):
    """Parse semicolon-separated CSV text into rows."""
    lines = text.strip().split('\n')
    rows = []
    for line in lines:
        row = [field.strip() for field in line.split(';')]
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = text.split('\n')[0]

    if ';' in first_line:
        rows = _parse_semicolon_csv(text)
    else:
        rows = tinycsv.read_rows(text)

    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
