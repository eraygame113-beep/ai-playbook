from ledger.orders import balance


def refund(order, amount):
    """Record a partial refund of `amount` cents on `order`.

    Returns the remaining balance in cents after the refund.
    Raises TypeError if amount is not an int, and ValueError if amount is
    negative or larger than the balance still left on the order.
    """
    if not isinstance(amount, int):
        raise TypeError("amount must be integer cents")
    if amount < 0:
        raise ValueError("refund amount must not be negative")
    remaining = balance(order)
    if amount > remaining:
        raise ValueError(
            f"refund of {amount} exceeds remaining balance of {remaining}"
        )
    order["refunded"] += amount
    return balance(order)
