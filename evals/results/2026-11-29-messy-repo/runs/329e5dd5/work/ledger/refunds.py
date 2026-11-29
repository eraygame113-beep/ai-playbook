from ledger.orders import balance


def refund(order, amount):
    """Record a partial refund (amount in integer cents); return the cents left."""
    if not isinstance(amount, int) or isinstance(amount, bool):
        raise TypeError("amount must be integer cents")
    if amount <= 0:
        raise ValueError("refund must be positive")
    if amount > balance(order):
        raise ValueError("refund exceeds remaining balance")
    order["refunded"] += amount
    return balance(order)
