from shop.pricing import format_money


def invoice_lines(amounts):
    return [format_money(a) for a in amounts]


def grand_total(amounts):
    """Return the numeric total of the invoice amounts."""
    return round(sum(amounts), 2)
