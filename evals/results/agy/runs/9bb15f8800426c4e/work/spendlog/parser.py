"""Parsing of expense lines like '2024-03-01,food,12.50'."""
from datetime import date


class ParseError(ValueError):
    pass


def parse_line(line):
    """Return (date, category, amount) for one CSV line."""
    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 3:
        raise ParseError("expected 3 fields, got %d: %r" % (len(parts), line))
    day_text, category, amount_text = parts
    try:
        day = date.fromisoformat(day_text)
    except ValueError:
        raise ParseError("bad date: %r" % day_text)
    if not category:
        raise ParseError("empty category")
    try:
        amount = float(amount_text)
    except ValueError:
        raise ParseError("bad amount: %r" % amount_text)
    if amount < 0:
        raise ParseError("negative amount: %r" % amount_text)
    return day, category.lower(), amount


def parse_lines(lines):
    """Parse many lines, skipping blanks and '#' comments."""
    entries = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        entries.append(parse_line(line))
    return entries
