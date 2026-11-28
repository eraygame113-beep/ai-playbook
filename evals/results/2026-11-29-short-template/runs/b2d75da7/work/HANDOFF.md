# Handoff

- `parse_age` (app/age.py) now raises ValueError for ages below 0 or above 150. 0 and 150 are allowed.
- Tests added in tests/test_age.py: negative, too old, and both bounds.
- `AgeChecks` did not inherit `unittest.TestCase`, so the old age tests never ran. It does now.
