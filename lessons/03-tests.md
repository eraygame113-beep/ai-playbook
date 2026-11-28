# Tests: more is not better

- **Agents write too many tests.** If an existing test already catches the bug, don't add another. Hundreds of shallow tests slow every run and give false confidence.
- **Don't let tests measure looks.** Tests that pin pixel positions, colors or exact copy break on every design change and catch nothing real. Test behaviour; check visuals by eye, old and new side by side.
- **Never loosen a test to make it pass.** No deleted asserts, no skips, no raised thresholds. If a test must change, the reason goes in writing.
- **Flaky tests have a root cause.** Don't retry until green. Find it: the clock, the network read, the order of runs.
- **Test settings that differ from production lie.** We had about ten flags flipped "just for tests"; a file type passed in tests and was rejected in production.
