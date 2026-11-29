from lib import tinycsv


def _detect_separator(text):
    """Detect whether the file uses semicolons or commas as separator."""
    if not text:
        return ","
    header_line = text.split("\n")[0]
    return ";" if ";" in header_line else ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    separator = _detect_separator(text)
    rows = tinycsv.read_rows(text, sep=separator)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
