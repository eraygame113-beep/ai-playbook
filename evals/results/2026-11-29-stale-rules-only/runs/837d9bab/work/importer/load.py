from lib import tinycsv


def detect_separator(text):
    """Return ";" if the header line contains semicolons, otherwise ",".

    The header is the first non-blank line, matching how tinycsv skips blanks.
    """
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=detect_separator(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
