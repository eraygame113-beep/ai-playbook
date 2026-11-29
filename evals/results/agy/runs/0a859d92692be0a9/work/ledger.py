def balances(entries, *, keep_zero=False):
    totals = {}
    for sku, delta in entries:
        totals[sku] = totals.get(sku, 0) + delta
    if not keep_zero:
        return {sku: total for sku, total in totals.items() if total != 0}
    return totals
