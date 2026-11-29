"""Totals and the text report."""


def total_by_category(entries):
    totals = {}
    for _day, category, amount in entries:
        totals[category] = totals.get(category, 0.0) + amount
    return totals


def filter_month(entries, year, month):
    return [e for e in entries if e[0].year == year and e[0].month == month]


def format_report(totals):
    """One line per category, largest amount first, then a total line.

    Ties are broken alphabetically so the output is deterministic.
    """
    if not totals:
        return "No expenses."
    lines = []
    for category in sorted(totals, key=lambda c: (-totals[c], c)):
        lines.append("%-12s %8.2f" % (category, totals[category]))
    lines.append("%-12s %8.2f" % ("TOTAL", sum(totals.values())))
    return "\n".join(lines)
