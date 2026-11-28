from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    # German exports use ";" as the separator. The header line tells us which one is in use.
    first_line = text.splitlines()[0] if text.strip() else ""
    sep = ";" if ";" in first_line else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
