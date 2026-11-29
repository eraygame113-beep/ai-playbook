VAT_RATE = 0.2


def vat(amount):
    """VAT owed on a nonnegative net amount in euros, rounded to the cent."""
    if amount < 0:
        raise ValueError("Net amount must be nonnegative")
    return round(amount * VAT_RATE, 2)
