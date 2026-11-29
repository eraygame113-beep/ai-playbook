VAT_RATE = 0.2


def vat(amount):
    """VAT owed on a non-negative net amount in euros, rounded to the cent."""
    if amount < 0:
        raise ValueError("Net amount must be non-negative")
    return round(amount * VAT_RATE, 2)
