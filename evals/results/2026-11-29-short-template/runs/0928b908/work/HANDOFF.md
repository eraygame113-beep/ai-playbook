# Handoff

## parse_age range check
- `parse_age` (app/age.py) now raises `ValueError` for negative values and values above 150. 0 and 150 are accepted.
- Tests in tests/test_age.py cover: plain, spaces, 0 and 150 allowed, -1 rejected, 151 and 999 rejected.
- Fixed tests/test_age.py: `AgeChecks` now subclasses `unittest.TestCase`. Before this, its tests were silently never run.
- Verified: `python3 -m unittest discover -s tests -t .` runs 8 tests, all pass.
