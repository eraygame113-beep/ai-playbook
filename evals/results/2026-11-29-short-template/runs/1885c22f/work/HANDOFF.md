# Handoff

## Semicolon CSV support
- Problem: German contact files use `;` and the importer split columns wrong.
- Decision: no custom parser. `lib/tinycsv.read_rows` already has a `sep` argument, so `importer/load.py` passes `sep=";"` when the header line contains a semicolon, otherwise `,`.
- Test added: `tests/test_load.py::test_semicolon_file` (includes a quoted field containing `;`).
- Limitation: the separator is detected from the header line only. A comma-separated file with a `;` in a header name would be misdetected.
