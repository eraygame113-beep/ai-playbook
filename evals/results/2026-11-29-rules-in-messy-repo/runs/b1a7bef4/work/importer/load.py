from lib import tinycsv


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line contains semicolons (common for German exports)
    are parsed as semicolon-separated; everything else as comma-separated.
    """
    lines = text.splitlines()
    first = next((l for l in lines if l.strip()), "")
    sep = ";" if ";" in first else ","
    rows = tinycsv.read_rows(text, sep=sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
