from ledger.orders import balance


def refund(order, amount):
    """Record a partial refund of `amount` cents on `order`.

    Returns the amount left on the order, in cents, after the refund.
    Raises ValueError if the refund is not positive or exceeds the balance.
    """
    if not isinstance(amount, int) or isinstance(amount, bool):
        raise TypeError("refund amount must be integer cents")
    if amount <= 0:
        raise ValueError("refund amount must be positive")
    left = balance(order)
    if amount > left:
        raise ValueError("refund exceeds remaining balance")
    order["refunded"] += amount
    return balance(order)
