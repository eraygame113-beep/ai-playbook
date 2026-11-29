from lib import tinycsv


def _detect_sep(text):
    """Use ";" when the header line contains semicolons (German-style exports), else ","."""
    lines = text.splitlines()
    header_line = lines[0] if lines else ""
    return ";" if ";" in header_line else ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=_detect_sep(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
