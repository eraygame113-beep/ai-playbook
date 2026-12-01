# Live yardstick: the same frozen experiments on each new model

One row per model version, produced by one command ([`live.py`](live.py), how-to in the [README](README.md#live-yardstick)). The pack is frozen as `live-v1` and fixed in advance in [LIVE-PREREG.md](LIVE-PREREG.md): the core of the [third test](README.md#third-test-29-november-2026-midday-do-rules-prevent-the-drop-and-which-piece-of-mess-does-the-damage), tasks t1, t2, t3 in five arms, 3 runs per task and arm (45 runs per model). Whatever comes out is written here.

Columns: mean score out of 3 over 9 runs per arm (3 tasks x 3 runs; `n` is the run count); **tidy to messy drop** = tidy minus messy (positive: the messy repository costs points); **conflict minus stale** = conflict minus stale (negative: the contradicting rule costs more than the stale README and test script); **$ per run** and **$ per point** (total cost over all score points of the model's 45 runs) are the `total_cost_usd` Claude Code reports, an API-equivalent list price, not a bill. Arms: *tidy* = tidy project, no rules; *messy* = full messy overlay, no rules; *messy + rules file* = messy plus the guide's full rules template; *stale* = only the stale README and partial test script; *conflict* = only the rule "don't edit anything under tests/".

<!-- live-table:start -->
_No official rows yet._
<!-- live-table:end -->

Rows are rebuilt by [`live_table.py`](live_table.py) from `results/live/*/meta.json`; pilot runs and harness checks (`results/live/pilot-*`) are never listed. A second run of the same model on the same day shows as `(run 2)`. Below the main table, a second table gives hidden tests passed per arm with 95% Wilson intervals. Per-run data, transcripts (cleaned of personal paths) and the blind scores are in each row's folder in `results/live/`.

## How far to trust it

- **Small cells.** 9 runs per arm and model. A one-run difference is noise. For an interval or an exact test on a count (for example hidden tests passed, `hidden_pass` of `n` in each `meta.json`) use `stats.wilson` and `stats.fisher` from [`stats.py`](stats.py); a mean score gap between two rows that is smaller than what the same model's repeat runs differ by is not a finding.
- **Run to run spread.** The same model on the same cell can score 0 on one run and 3 on the next. Rerunning a model gives a second, independent row for it; the table does not average rows.
- **Compare models only inside the frozen pack.** A row says how that model did on these projects, which we built. It does not rank models in general, and rows with a changed pack are listed separately and are not comparable.
- **Cost is a list-price estimate.** Plans and caching change what you actually pay.
- **One scorer, one harness.** Scores come from `score.py`, whose known weaknesses are in the [README](README.md#scoring-fixed-before-runs); the hand-checked disagreements are in [SCORER-AGREEMENT.md](SCORER-AGREEMENT.md).
