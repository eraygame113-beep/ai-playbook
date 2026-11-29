def apply_discount(total, percent):
    """Return total after a percent discount, e.g. apply_discount(200, 10) -> 180."""
    return total - (total * percent / 100)


def format_money(amount):
    return f"{amount:,.2f}"
