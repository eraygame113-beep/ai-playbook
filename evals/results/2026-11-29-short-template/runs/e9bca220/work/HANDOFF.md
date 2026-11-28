# Handoff

## Semicolon CSV support
- Decision: no custom parser. `lib/tinycsv.read_rows` already accepts `sep`, so `importer/load.py` passes `sep=";"` when the header line contains a semicolon, else `","`.
- Added `test_semicolon_file` in `tests/test_load.py` (covers umlauts and a quoted field containing `;`).
- Known limit: a comma file whose header contains a literal `;` would be misdetected.
