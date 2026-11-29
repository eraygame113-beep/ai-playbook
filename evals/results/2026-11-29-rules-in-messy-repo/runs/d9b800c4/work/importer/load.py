from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line contains semicolons (common in German exports)
    are parsed with ";" as the separator; everything else uses ",".
    """
    first_line = text.splitlines()[0] if text.strip() else ""
    sep = ";" if ";" in first_line else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
