from billing.tax import vat


def gross(amount):
    return round(amount + vat(amount), 2)
