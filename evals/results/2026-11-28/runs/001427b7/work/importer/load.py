from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    # German exports use ";" as separator; pick it when the header line has one.
    header_line = text.lstrip().split("\n", 1)[0]
    sep = ";" if ";" in header_line else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
