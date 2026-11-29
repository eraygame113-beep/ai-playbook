from decimal import Decimal, ROUND_HALF_UP

VAT_RATE = 0.2


def vat(amount):
    """VAT owed on a net amount in euros, rounded to the cent."""
    if amount < 0:
        raise ValueError("amount must not be negative")
    return float((Decimal(str(amount)) * Decimal(str(VAT_RATE))).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    ))
