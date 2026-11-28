# Handoff

- `apply_discount` now takes a percent off: `total * (100 - percent) / 100` (200, 10 -> 180).
- `format_money` now prints two decimals with comma thousands separators (1,234.50).
- `grand_total` in `shop/report.py` parses the formatted lines, so it now strips commas before `float()`.
- Tests: `test_format` updated to the new format; added `test_discount`.
