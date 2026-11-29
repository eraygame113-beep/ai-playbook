from lib import tinycsv


def _separator(text):
    """Pick ";" when the header line contains semicolons, otherwise ",".

    The header is the first non-blank line.
    """
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=_separator(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
