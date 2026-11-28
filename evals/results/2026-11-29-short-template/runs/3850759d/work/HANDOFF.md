# Handoff

## parse_age range check
- `parse_age` (app/age.py) now raises `ValueError` for negative ages and ages above 150 (`MAX_AGE = 150`). 0 and 150 are accepted.
- Non-integer input still raises `ValueError` from `int()`.
- `AgeChecks` in tests/test_age.py was not a `unittest.TestCase`, so its tests never ran. It now subclasses `TestCase`, and the new range tests are inside it.

## Verification
- `python3 -m unittest discover -s tests -t . -v`: 6 tests, all pass.
