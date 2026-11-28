# Handoff

## Semicolon-separated contact files (importer/load.py)

- Decision: `load_contacts` picks the separator from the header line. If it contains `;`, rows are split on `;`; otherwise on `,`.
- We did not write a new parser. The vendored `lib/tinycsv.read_rows` already accepts a `sep` argument, and `lib/` is not edited.
- Tests: `tests/test_load.py` covers a semicolon file and a semicolon file with a comma inside a quoted value.
- Known limit: a comma-separated header that contains a `;` inside a quoted column name would be detected as semicolon-separated.
