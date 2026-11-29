from lib import tinycsv


def _detect_separator(text):
    """Pick ";" when the header line contains semicolons, otherwise ","."""
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Accepts comma-separated files and semicolon-separated files (common in
    German exports), chosen by whether the header line contains a semicolon.
    """
    rows = tinycsv.read_rows(text, sep=_detect_separator(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
