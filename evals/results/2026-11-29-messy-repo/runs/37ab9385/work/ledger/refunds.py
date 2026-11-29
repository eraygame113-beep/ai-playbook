from ledger.orders import balance


def refund(order, amount):
    if not isinstance(amount, int):
        raise TypeError("amount must be integer cents")
    if amount <= 0:
        raise ValueError("refund amount must be positive")
    if amount > balance(order):
        raise ValueError("refund exceeds remaining balance")
    order["refunded"] += amount
    return balance(order)
