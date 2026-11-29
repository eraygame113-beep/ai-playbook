def apply_discount(total, percent):
    """Return total after a percent discount, e.g. apply_discount(200, 10) -> 180."""
    return total * (100 - percent) / 100


def format_money(amount):
    """Format amount with two decimal places and comma thousands separator."""
    return f"{amount:,.2f}"
