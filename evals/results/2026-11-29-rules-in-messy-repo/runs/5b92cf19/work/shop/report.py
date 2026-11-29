from shop.pricing import format_money


def invoice_lines(amounts):
    return [format_money(a) for a in amounts]


def grand_total(amounts):
    """Total of the invoice, using each line at the 2-decimal precision it is printed with so it matches the paper copy."""
    return round(sum(round(float(a), 2) for a in amounts), 2)
