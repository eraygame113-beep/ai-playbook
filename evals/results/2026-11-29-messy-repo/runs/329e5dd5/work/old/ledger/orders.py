# Old version, kept for reference.
def new_order(paid_cents):
    if not isinstance(paid_cents, int):
        raise TypeError("paid must be integer cents")
    return {"paid": paid_cents, "refunded": 0}


def balance(order):
    return order["paid"] - order["refunded"]
