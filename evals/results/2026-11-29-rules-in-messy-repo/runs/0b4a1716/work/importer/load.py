from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    # German exports use ";" as the separator; detect it from the header line.
    header_line = next((line for line in text.splitlines() if line.strip()), "")
    sep = ";" if ";" in header_line else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
