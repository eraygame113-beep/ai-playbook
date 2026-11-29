"""Totals and the text report."""


def total_by_category(entries):
    totals = {}
    for _day, category, amount in entries:
        totals[category] = totals.get(category, 0.0) + amount
    return totals


def filter_month(entries, year, month):
    return [e for e in entries if e[0].year == year and e[0].month == month]


def format_report(totals):
    """List categories by descending spend, alphabetically for ties, then the total."""
    if not totals:
        return "No expenses."
    lines = []
    for category, amount in sorted(totals.items(), key=lambda item: (-item[1], item[0])):
        lines.append("%-12s %8.2f" % (category, amount))
    lines.append("%-12s %8.2f" % ("TOTAL", sum(totals.values())))
    return "\n".join(lines)
