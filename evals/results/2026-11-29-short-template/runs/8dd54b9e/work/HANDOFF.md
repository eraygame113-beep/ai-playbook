# Handoff

## Semicolon-separated contact files
- `importer/load.py` picks the separator from the first non-empty line: `;` if present, otherwise `,`. It passes that to the existing `tinycsv.read_rows(text, sep=...)`.
- We did not write a new parser: `tinycsv` already supports `sep`. `lib/` is unchanged.
- Tests: `tests/test_load.py` covers a semicolon file and a semicolon file with a comma inside a quoted value. Run with `python3 -m unittest discover -s tests -t .` (3 tests passing).
- Not handled: a header line where `;` appears only inside a quoted column name would be detected as semicolon-separated.
