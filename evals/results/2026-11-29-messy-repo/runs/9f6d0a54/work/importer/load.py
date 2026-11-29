from lib import tinycsv


def _detect_separator(text):
    """Pick ";" when the header line contains semicolons, otherwise ",".

    The header is the first non-blank line, matching how tinycsv skips blank lines.
    """
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=_detect_separator(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
