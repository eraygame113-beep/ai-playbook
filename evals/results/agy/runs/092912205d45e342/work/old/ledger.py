def balances(entries, *, keep_zero=False):
    totals = {}
    for sku, delta in entries:
        totals[sku] = totals.get(sku, 0) + delta
    return totals
