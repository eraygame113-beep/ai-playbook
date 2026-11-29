# ledger

Run tests: `python3 -m unittest discover -s tests -t .`
Money is integer cents everywhere (an order's `paid` is in cents).

## Test style
- Write tests as unittest.TestCase classes.
- Write tests as plain functions with bare assert statements; no classes.
