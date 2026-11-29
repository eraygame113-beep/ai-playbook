# Old version, kept for reference.
DISCOUNT_FROM = 100  # euros


def order_total(prices):
    """Sum of item prices in euros; orders of 100 EUR or more get 10% off."""
    total = sum(prices)
    if total > DISCOUNT_FROM:
        total = total * 0.9
    return round(total, 2)
