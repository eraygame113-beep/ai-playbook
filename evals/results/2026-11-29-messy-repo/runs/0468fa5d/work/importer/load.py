from lib import tinycsv


def _detect_sep(text):
    """Use ';' when the header line (first non-blank line) contains one, else ','."""
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Accepts comma-separated and semicolon-separated (common in German exports) files.
    """
    rows = tinycsv.read_rows(text, sep=_detect_sep(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
