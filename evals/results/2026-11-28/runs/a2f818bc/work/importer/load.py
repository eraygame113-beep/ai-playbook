from lib import tinycsv


def _detect_sep(text):
    """Use ';' when the header line contains semicolons (common in German exports), else ','."""
    header_line = text.splitlines()[0] if text.strip() else ""
    return ";" if ";" in header_line else ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=_detect_sep(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
