from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    header_line = next((line for line in text.splitlines() if line.strip()), "")
    unquoted_parts = header_line.split('"')[::2]
    separator = ";" if any(";" in part for part in unquoted_parts) else ","
    rows = tinycsv.read_rows(text, sep=separator)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
