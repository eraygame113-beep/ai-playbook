from lib import tinycsv


def _separator_for(text):
    """Use ';' when the header line contains semicolons, otherwise ','."""
    header_line = text.split("\n", 1)[0]
    return ";" if ";" in header_line else ","


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row."""
    # Excel often writes a UTF-8 byte order mark; drop it so the first header name is clean.
    text = text.lstrip("﻿")
    rows = tinycsv.read_rows(text, sep=_separator_for(text))
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
