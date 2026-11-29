from lib import tinycsv

BOM = "﻿"  # Excel often writes this at the start of UTF-8 CSV exports


def _header_uses_semicolons(text):
    """True if the header line has a ';' outside of quoted fields."""
    line = next((ln for ln in text.splitlines() if ln.strip()), "")
    quoted = False
    for ch in line:
        if ch == '"':
            quoted = not quoted
        elif ch == ";" and not quoted:
            return True
    return False


def _read_semicolon_rows(text):
    """Split semicolon-separated text into rows (lists of strings).

    Quoting works like tinycsv: "..." wraps a field and "" inside a quoted
    field is a literal quote.
    """
    text = text.lstrip(BOM)
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row, field, quoted, i = [], "", False, 0
        while i < len(line):
            ch = line[i]
            if quoted:
                if ch == '"' and i + 1 < len(line) and line[i + 1] == '"':
                    field += '"'
                    i += 1
                elif ch == '"':
                    quoted = False
                else:
                    field += ch
            elif ch == '"':
                quoted = True
            elif ch == ";":
                row.append(field)
                field = ""
            else:
                field += ch
            i += 1
        row.append(field)
        rows.append(row)
    return rows


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line uses ';' (common in German exports) are parsed
    as semicolon-separated; everything else goes through tinycsv as before.
    """
    if _header_uses_semicolons(text):
        rows = _read_semicolon_rows(text)
    else:
        rows = tinycsv.read_rows(text)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
