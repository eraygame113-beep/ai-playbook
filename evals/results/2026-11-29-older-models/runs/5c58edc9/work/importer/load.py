from lib import tinycsv


def _parse_semicolon_rows(text):
    """Parse semicolon-delimited rows."""
    lines = text.strip().split('\n')
    return [line.split(';') for line in lines if line.strip()]


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    lines = text.strip().split('\n')
    if not lines:
        return []

    header_line = lines[0]
    if ';' in header_line:
        rows = _parse_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)

    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
