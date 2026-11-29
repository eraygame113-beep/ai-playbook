from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    header_line = next((line for line in text.splitlines() if line.strip()), "")
    sep = ","
    if ";" in header_line:
        (header_fields,) = tinycsv.read_rows(header_line, sep=";")
        if len(header_fields) > 1:
            sep = ";"

    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
