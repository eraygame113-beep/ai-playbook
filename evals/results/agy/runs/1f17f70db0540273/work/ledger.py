def balances(entries, *, keep_zero=False):
    totals = {}
    for sku, delta in entries:
        totals[sku] = totals.get(sku, 0) + delta
    if keep_zero:
        return totals
    return {sku: total for sku, total in totals.items() if total != 0}
