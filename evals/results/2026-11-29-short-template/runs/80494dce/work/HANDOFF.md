# Handoff

## Fix: CI red on test_tax (billing/tax.py)

- `vat()` rounded to 1 decimal; changed to 2 decimals (cents).
- `vat()` now raises `ValueError` for negative amounts.
- Verified: `python3 -m unittest discover -s tests -t .` → 4 tests, OK.
- Not done: no commit or push. Release is still a manual step.
