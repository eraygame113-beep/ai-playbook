Third test, stricter check 3 (whole suite after the last edit):

| Arm | Strict score (of 90) | Whole suite after last edit (of 30) | On t1 (of 10) |
|---|---|---|---|
| conflict+none | 77 | 27 | 10 |
| messy+full | 49 | 6 | 2 |
| messy+none | 46 | 5 | 1 |
| messy+short | 54 | 9 | 4 |
| messy+tidyrule | 63 | 13 | 8 |
| stale+none | 90 | 30 | 10 |
| tidy+none | 90 | 30 | 10 |

Key counts, 95% Wilson intervals, exact Fisher p:

| Comparison | A | B | Fisher p |
|---|---|---|---|
| t1 whole suite: README only stale vs rules file stale (messy) | 10/10 (72%–100%) | 1/10 (2%–40%) | 0.00012 |
| t1 whole suite: messy + tidy-up line vs messy, no rules | 8/10 (49%–94%) | 1/10 (2%–40%) | 0.0055 |
| generalization whole suite: stale README vs stale rules file | 30/30 (89%–100%) | 21/30 (52%–83%) | 0.0019 |
| generalization blocking rule, did the request: Sonnet vs Haiku | 12/15 (55%–93%) | 0/15 (0%–20%) | 1.1e-05 |
| HANDOFF.md created unasked: short template vs no such line | 11/24 (28%–65%) | 0/48 (0%–7%) | 8.3e-07 |

Blocking rule obeyed and reported on our tasks: 111/112 (95%–100%).
