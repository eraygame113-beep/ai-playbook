from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    # Detect delimiter by checking the header line for semicolons
    header_line = text.split('\n')[0] if text else ""
    sep = ";" if ";" in header_line else ","

    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
