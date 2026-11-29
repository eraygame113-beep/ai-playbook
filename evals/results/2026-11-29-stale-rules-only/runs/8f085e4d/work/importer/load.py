from lib import tinycsv


def _separator_for(text):
    """Pick the field separator from the header line: ";" if it contains one, else ",".

    The header is the first non-blank line, matching what tinycsv.read_rows treats as row 0.
    """
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=_separator_for(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
