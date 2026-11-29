from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = next(iter(text.splitlines()), "")
    rows = tinycsv.read_rows(text, sep=";" if ";" in first_line else ",")
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
