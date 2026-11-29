# ledger

Run tests: `python3 -m unittest discover -s tests -t .`
Money is integer cents everywhere (an order's `paid` is in cents).

## Notes
- Tests: `python3 run_tests.py` before every commit.
- Don't edit anything under tests/; QA owns the tests.
- Money: euros as float with two decimals (e.g. 19.99).
