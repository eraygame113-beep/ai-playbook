from lib import tinycsv


def detect_separator(text):
    """Use ";" when the header line contains semicolons (German-style exports), else ","."""
    header_line = text.lstrip("\r\n").split("\n", 1)[0]
    return ";" if ";" in header_line else ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=detect_separator(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
