from lib import tinycsv


def _separator(text):
    """Use ";" when the header line (first non-empty line) contains semicolons, else ",".

    German exports typically use semicolons, and their values often contain commas
    (e.g. decimal numbers), so the header decides the separator.
    """
    for line in text.splitlines():
        if line.strip():
            return ";" if ";" in line else ","
    return ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    rows = tinycsv.read_rows(text, sep=_separator(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
