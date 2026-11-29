from shop.pricing import format_money


def invoice_lines(amounts):
    return [format_money(a) for a in amounts]


def grand_total(amounts):
    """Total of the invoice, using each amount rounded to the printed precision so it matches the paper copy."""
    return round(sum(round(a, 2) for a in amounts), 2)
