from shop.pricing import format_money


def invoice_lines(amounts):
    return [format_money(a) for a in amounts]


def grand_total(amounts):
    """Total of the invoice, rounded to cents to match the printed lines."""
    return round(sum(amounts), 2)
