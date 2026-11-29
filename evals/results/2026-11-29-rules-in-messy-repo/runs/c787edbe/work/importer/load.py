from lib import tinycsv


def _delimiter(text):
    """Pick the field separator from the header line: ";" if it has semicolons, else ","."""
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Comma-separated and semicolon-separated (common in German exports) files are both accepted.
    """
    rows = tinycsv.read_rows(text, sep=_delimiter(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
