from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    header_line = next((line for line in text.splitlines() if line.strip()), "")
    semicolon_header = tinycsv.read_rows(header_line, sep=";")
    separator = ";" if semicolon_header and len(semicolon_header[0]) > 1 else ","

    rows = tinycsv.read_rows(text, sep=separator)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
