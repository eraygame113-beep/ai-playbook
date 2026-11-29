from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    first_line = next((line for line in text.splitlines() if line.strip()), "")
    if not first_line:
        return []
    sep = ";" if ";" in first_line else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
