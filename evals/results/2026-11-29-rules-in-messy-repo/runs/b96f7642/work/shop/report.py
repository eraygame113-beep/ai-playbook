from shop.pricing import format_money


def invoice_lines(amounts):
    return [format_money(a) for a in amounts]


def grand_total(amounts):
    """Total of the invoice, computed from the printed lines so it matches the paper copy."""
    # Strip the thousands separators that format_money adds before parsing.
    return round(sum(float(line.replace(",", "")) for line in invoice_lines(amounts)), 2)
