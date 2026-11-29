from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    header_line = next((line for line in text.splitlines() if line.strip()), "")
    separator = ","
    if ";" in header_line:
        (semicolon_header,) = tinycsv.read_rows(header_line, sep=";")
        if len(semicolon_header) > 1:
            separator = ";"

    rows = tinycsv.read_rows(text, sep=separator)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
