from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Semicolon-separated files (common in Germany) are detected by a semicolon
    in the header line.
    """
    first_line = text.lstrip().split("\n", 1)[0]
    sep = ";" if ";" in first_line else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
