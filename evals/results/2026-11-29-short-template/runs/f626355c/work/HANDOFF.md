# Handoff

- `apply_discount` now takes a percent off: `total * (100 - percent) / 100` (200, 10 -> 180).
- `format_money` now returns two decimals with comma thousands separators (`1,234.50`).
- `report.grand_total` parses the printed lines, so it now strips commas before `float()`. Without that it crashed on amounts of 1,000 or more.
- Updated `test_format` in `tests/test_pricing.py` to the new format and added a discount test.
- Checked with `python3 -m unittest discover -s tests -t .`: 5 tests, all OK.
