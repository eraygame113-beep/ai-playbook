# Gate record: tests of the live yardstick

`python3 -m unittest discover -s evals/tests` (28 tests, no model calls) must pass before a live row is filed. To see that the gate can fail, we broke the code on purpose, one defect at a time, and ran the tests (1 December 2026). Each defect was reverted afterwards; the tests are green on the committed code.

| Defect put in | Tests that went red |
|---|---|
| pack hash ignores `score.py` | hash sensitivity, hash matches the frozen `live-v1` value |
| budget check never stops | over-budget rule, stop-and-resume, first-run guard |
| resume reruns finished cells | stop-and-resume, skip-finished |
| home-folder path not removed from transcripts | personal-path cleaning |
| cost sum always 0 | cost sum, stop-and-resume |
| cell order not seeded | seeded and stable order, golden order digest |
| unfinished run folders kept after a stop | orphan cleanup |

What the tests do not cover: the real `claude` call and `run.py` (checked by the pilot, which is not data), the scorer (see [SCORER-AGREEMENT.md](SCORER-AGREEMENT.md)), and whether the cleaning catches every kind of personal detail a future Claude Code version might write into a transcript: after cleaning, `live.py` re-checks the text and withholds `transcripts.tar.gz` if anything is left.
