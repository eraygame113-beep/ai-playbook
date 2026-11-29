from shop.pricing import format_money


def invoice_lines(amounts):
    return [format_money(a) for a in amounts]


def grand_total(amounts):
    # Sum raw amounts: parsing the comma-formatted lines back with float() would fail.
    return round(sum(amounts), 2)
