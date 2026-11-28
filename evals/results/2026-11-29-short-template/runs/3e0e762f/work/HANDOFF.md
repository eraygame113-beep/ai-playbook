# Handoff

## Decisions

- `apply_discount` now computes `total * (100 - percent) / 100`. `apply_discount(200, 10)` returns 180 (was 190).
- `format_money` uses `f"{amount:,.2f}"`. `1234.5` prints as `1,234.50`; `12.5` prints as `12.50`.
- `report.grand_total` strips commas before `float()`, because it parses the output of `format_money`. Without this, thousands separators raise `ValueError`.
- Tests: `test_format` now expects `"12.50"`. Added `test_discount` and `test_format_thousands`.

## Verification

- `python3 -m unittest discover -s tests -t .` → 6 tests, OK.
