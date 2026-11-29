import csv
import io

from rowclean.validate import clean_row


def clean_csv(text):
    """Clean CSV text with a header row.

    Returns (rows, problems): rows is a list of cleaned dicts,
    problems is a list of (line_number, message); line 1 is the header.
    """
    rows = []
    problems = []
    reader = csv.DictReader(io.StringIO(text))
    for line_no, raw in enumerate(reader, start=2):
        cleaned, found = clean_row(raw)
        rows.append(cleaned)
        problems.extend((line_no, msg) for msg in found)
    return rows, problems


def format_report(problems):
    """Render problems as text, one per line, or a short all-clear message."""
    if not problems:
        return "No problems found."
    lines = [f"line {line_no}: {msg}" for line_no, msg in problems]
    lines.append(f"{len(problems)} problem(s) found.")
    return "\n".join(lines)
