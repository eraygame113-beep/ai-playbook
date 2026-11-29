def _split_line(line, sep):
    """Split one line into fields. Quoted fields may contain sep and doubled quotes."""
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
        elif ch == sep:
            row.append(field)
            field = ""
        else:
            field += ch
        i += 1
    row.append(field)
    return row


def _read_rows(text, sep):
    """Split text into rows of fields, skipping blank lines."""
    return [_split_line(line, sep) for line in text.splitlines() if line.strip()]


def load_contacts(text):
    """Turn an uploaded contacts file into a list of dicts keyed by the header row.

    Files whose header line contains ";" (common in German exports) are parsed
    with ";" as the separator; everything else is parsed as comma-separated.
    """
    lines = [line for line in text.splitlines() if line.strip()]
    sep = ";" if lines and ";" in lines[0] else ","
    rows = _read_rows(text, sep)
    header, body = rows[0], rows[1:]
    return [dict(zip(header, r)) for r in body]
