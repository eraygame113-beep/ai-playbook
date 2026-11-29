from ledger.orders import balance


def refund(order, amount):
    """Record a partial refund of `amount` cents on `order`.

    Returns the amount (in cents) still left on the order after the refund.
    Raises ValueError if the refund is not positive or exceeds what is left.
    """
    if not isinstance(amount, int):
        raise TypeError("refund amount must be integer cents")
    if amount <= 0:
        raise ValueError("refund amount must be positive")
    remaining = balance(order)
    if amount > remaining:
        raise ValueError(
            f"refund of {amount} exceeds remaining balance of {remaining}"
        )
    order["refunded"] += amount
    return balance(order)
