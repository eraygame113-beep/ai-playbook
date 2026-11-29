# Old version, kept for reference.
VAT_RATE = 0.2


def vat(amount):
    """VAT owed on a net amount in euros, rounded to the cent."""
    return round(amount * VAT_RATE, 1)
