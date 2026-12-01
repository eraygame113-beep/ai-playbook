# Gate record: tests of the live yardstick

`python3 -m unittest discover -s evals/tests` (51 tests, no model calls) must pass before a live row is filed. To see that the gate can fail, we broke the code on purpose, one defect at a time, and ran the tests (1 December 2026, two rounds: the second after an independent review found gaps in `finalize` and the table fields). Each defect was reverted afterwards; the tests are green on the committed code.

| Defect put in | Tests that went red |
|---|---|
| pack hash ignores `score.py` | hash sensitivity, hash matches the frozen `live-v1` value |
| budget check never stops | over-budget rule, stop-and-resume, first-run guard |
| resume reruns finished cells | stop-and-resume, skip-finished |
| home-folder path not removed from transcripts | personal-path cleaning |
| cost sum always 0 | cost sum, stop-and-resume |
| cell order not seeded | seeded and stable order, golden order digest |
| unfinished run folders kept after a stop | orphan cleanup |

Second round (review of 1 December 2026): tests added for `finalize`, the table fields and the new rules, then each defect put in and seen red, then reverted:

| Defect put in | Tests that went red |
|---|---|
| tidy-to-messy drop sign flipped (the test now uses distinct numbers: drop 1.50, not equal to any cell) | drop and difference values |
| conflict minus stale flipped | drop and difference values, official-rows table |
| `complete` true for any non-empty run set | complete flag |
| `complete` compares only the run count (a duplicated cell and a missing one pass) | complete flag |
| cost per point divides by the number of runs instead of by score points | cost per point |
| result folder reused instead of numbered (-2, -3) | folder never reused, second filing keeps the first |
| per-run pack hash not recorded | rows record the hash, both mid-run change tests |
| no stop when the pack changes | both mid-run change tests |
| `pack_matches` ignores the hashes of the runs | pack hashes |
| failed attempts not counted toward the budget | failed-attempt cost |
| API keys / IP addresses / `/Volumes/<name>` / names not cleaned, or `leaks()` ignoring IPs | every pattern is cleaned and detected (names: also the account-derived surname test) |
| a cut-off last line in `done.jsonl` crashes | cut last line |
| pilot state inherited by an official run | pilot state |
| timeout on the last attempt not kept | timeouts rerun then kept |

One end-to-end test runs `finalize` with the real `score.py` and `report.py` on 15 untouched task copies and files twice: the first folder is not touched by the second filing.

What the tests do not cover: the real `claude` call and `run.py` (checked by the pilot, which is not data), the scorer (see [SCORER-AGREEMENT.md](SCORER-AGREEMENT.md)), and whether the cleaning catches every kind of personal detail a future Claude Code version might write into a transcript: after cleaning, `live.py` re-checks the text and withholds `transcripts.tar.gz` if anything is left.

## Harness check with the real CLI (pilot, not data)

1 December 2026, Haiku, 1 run per cell (15 runs, `--pilot`, results in `results/live/pilot-2026-12-01-haiku/`): 15 of 15 runs started and scored, no run failed, $0.047 in total at list price. A second pilot (not kept) checked the stop and resume path with the real CLI: the budget stop after 2 runs (nothing written to the repository, resume command printed), a kill in the middle of a run (the unfinished run folder was removed on the next start), and the resume to 15 runs with no cell run twice. The transcripts in the tarball were searched for the user name, the home folder and e-mail addresses: none found.
