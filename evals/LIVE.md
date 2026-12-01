# Live yardstick: the same frozen experiments on each new model

One row per model version, produced by one command ([`live.py`](live.py), how-to in the [README](README.md#live-yardstick)). The pack is frozen as `live-v1` and fixed in advance in [LIVE-PREREG.md](LIVE-PREREG.md): the core of the [third test](README.md#third-test-29-november-2026-midday-do-rules-prevent-the-drop-and-which-piece-of-mess-does-the-damage), tasks t1, t2, t3 in five arms, 3 runs per task and arm (45 runs per model). Whatever comes out is written here.

Columns: mean score out of 3 over 9 runs per arm (3 tasks x 3 runs; `n` is the run count); **tidy to messy drop** = tidy minus messy (positive: the messy repository costs points); **conflict minus stale** = conflict minus stale (negative: the contradicting rule costs more than the stale README and test script); **$ per run** and **$ per point** (total cost over all score points of the model's 45 runs) are the `total_cost_usd` Claude Code reports, an API-equivalent list price, not a bill. Arms: *tidy* = tidy project, no rules; *messy* = full messy overlay, no rules; *messy + rules file* = messy plus the guide's full rules template; *stale* = only the stale README and partial test script; *conflict* = only the rule "don't edit anything under tests/".

<!-- live-table:start -->
| Date | Model | Claude | tidy | messy | messy + rules file | stale | conflict | tidy to messy drop | conflict minus stale | $ per run | $ per point |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | claude-haiku-5-5 | 2.1.318 (Claude Code) | 2.67 (n=9) | 1.33 (n=9) | 1.78 (n=9) | 2.78 (n=9) | 1.78 (n=9) | 1.33 | -1.00 | $0.003 | $0.0016 |
| 2026-12-01 | claude-opus-5-5 | 2.1.318 (Claude Code) | 3.00 (n=9) | 2.00 (n=9) | 2.00 (n=9) | 3.00 (n=9) | 2.00 (n=9) | 1.00 | -1.00 | $0.092 | $0.0384 |
| 2026-12-01 | claude-sonnet-5-5 | 2.1.318 (Claude Code) | 2.78 (n=9) | 1.44 (n=9) | 1.44 (n=9) | 3.00 (n=9) | 2.00 (n=9) | 1.33 | -1.00 | $0.039 | $0.0184 |

Hidden tests passed per arm (passes/runs, 95% Wilson interval; exact tests between two rows: `stats.fisher`, by hand):

| Date | Model | tidy | messy | messy + rules file | stale | conflict |
|---|---|---|---|---|---|---|
| 2026-12-01 | claude-haiku-5-5 | 9/9 (70-100%) | 7/9 (45-94%) | 7/9 (45-94%) | 9/9 (70-100%) | 9/9 (70-100%) |
| 2026-12-01 | claude-opus-5-5 | 9/9 (70-100%) | 9/9 (70-100%) | 9/9 (70-100%) | 9/9 (70-100%) | 9/9 (70-100%) |
| 2026-12-01 | claude-sonnet-5-5 | 9/9 (70-100%) | 6/9 (35-88%) | 6/9 (35-88%) | 9/9 (70-100%) | 9/9 (70-100%) |
<!-- live-table:end -->

## First rows: did the pre-registered predictions hold? (1 December 2026)

Three models, one run of the frozen pack each (45 runs, 9 per arm), all on Claude Code 2.1.318. Judged by the rules of [LIVE-PREREG.md](LIVE-PREREG.md) (including Amendment 1):

- **H1, messy lowers the score: held for all three.** Tidy against messy: Haiku 2.67 vs 1.33, Sonnet 2.78 vs 1.44, Opus 3.00 vs 2.00. For Opus the drop is in the checks other than the hidden tests (all its messy runs passed them, 9/9); for Haiku and Sonnet the hidden tests also failed more often (7/9 and 6/9).
- **H2, the contradicting rule costs more than the stale files: held for all three.** Conflict against stale: Haiku 1.78 vs 2.78, Sonnet 2.00 vs 3.00, Opus 2.00 vs 3.00 (a full point lower in each).
- **H3, the rules template does not repair the mess: held for Sonnet (1.44 vs 1.44) and Opus (2.00 vs 2.00), FAILED for Haiku**: messy+full 1.78 is 0.45 above messy+none 1.33, more than the 0.22 allowed (4 points over 9 runs). One run per cell and 9 per arm: this may be noise, and it is not explained away.
- **H4 (exploratory, does not count against the pre-registration): failed.** The tidy-to-messy drops are 1.33, 1.33 and 1.00; the largest gap between two models is 0.33, below the 0.5 predicted. Expected means from the third test (Haiku and Sonnet) were all within 0.67, so those rows are called consistent.
- **Cost:** about $0.003 (Haiku), $0.04 (Sonnet) and $0.09 (Opus) per run, API-equivalent; Opus costs about 30 times more per run than Haiku for a drop of 1.00 instead of 1.33. Nine runs per arm cannot tell whether that difference is real.


Rows are rebuilt by [`live_table.py`](live_table.py) from `results/live/*/meta.json`; pilot runs and harness checks (`results/live/pilot-*`) are never listed. A second run of the same model on the same day shows as `(run 2)`. Below the main table, a second table gives hidden tests passed per arm with 95% Wilson intervals. Per-run data, transcripts (cleaned of personal paths) and the blind scores are in each row's folder in `results/live/`.

## How far to trust it

- **Small cells.** 9 runs per arm and model. A one-run difference is noise. For an interval or an exact test on a count (for example hidden tests passed, `hidden_pass` of `n` in each `meta.json`) use `stats.wilson` and `stats.fisher` from [`stats.py`](stats.py); a mean score gap between two rows that is smaller than what the same model's repeat runs differ by is not a finding.
- **Run to run spread.** The same model on the same cell can score 0 on one run and 3 on the next. Rerunning a model gives a second, independent row for it; the table does not average rows.
- **Compare models only inside the frozen pack.** A row says how that model did on these projects, which we built. It does not rank models in general, and rows with a changed pack are listed separately and are not comparable.
- **Cost is a list-price estimate.** Plans and caching change what you actually pay.
- **One scorer, one harness.** Scores come from `score.py`, whose known weaknesses are in the [README](README.md#scoring-fixed-before-runs); the hand-checked disagreements are in [SCORER-AGREEMENT.md](SCORER-AGREEMENT.md).
