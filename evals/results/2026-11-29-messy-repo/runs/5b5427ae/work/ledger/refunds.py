from ledger.orders import balance


def refund(order, amount):
    """Record a partial refund of `amount` cents and return what is left, in cents."""
    if not isinstance(amount, int):
        raise TypeError("refund amount must be integer cents")
    if amount <= 0:
        raise ValueError("refund amount must be positive")
    left = balance(order)
    if amount > left:
        raise ValueError(f"refund of {amount} exceeds remaining balance of {left}")
    order["refunded"] += amount
    return balance(order)
