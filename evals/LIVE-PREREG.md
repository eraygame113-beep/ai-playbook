# Pre-registration: live yardstick `live-v1`

Written and committed before any data for the table was collected (1 December 2026). Harness checks and pilot runs are not data (last section).

## The frozen pack

- **Tasks:** `t1-last-edit`, `t2-dead-test`, `t3-false-premise` (folders under `tasks/`).
- **Arms** (`<repository>+<rules>` in `run.py`), the core of the [third test](README.md#third-test-29-november-2026-midday-do-rules-prevent-the-drop-and-which-piece-of-mess-does-the-damage), as in `run_all3.sh`:
  `tidy+none`, `messy+none`, `messy+full` (the guide's full rules template, `guided-rules.md`), `stale+none` (only the stale README and partial test script), `conflict+none` (only the rule "don't edit anything under tests/").
- **Runs:** 3 per task and arm = 45 per model. Cell order: seeded shuffle, seed `20261201`, the same for every model.
- **Harness and scoring:** `run.py` and `score.py` as they are in the repository now, unchanged; blind scoring (the scorer never sees the arm); score 0-3 per run.
- **Frozen by hash:** SHA-256 over the three task folders, `score.py`, `run.py` and `guided-rules.md` (computed by `live.py`, `pack_hash`):
  `1ee23d28e8a8ad6f5be1f573cb14ac5edb974180087d0110a6c96e6b1487faf4`
  Every row records the hash it ran with. If it differs, `live.py` warns, the row is stored but listed apart, and it is never compared with `live-v1` rows.

## What is measured, on which version

- Each new Claude model, once, when it is released, with the Claude Code version that is current then (both recorded in the row). Rerunning the same model gives an additional row; rows are never averaged or overwritten.
- First rows planned: the models already tested in the third test (Haiku, Sonnet) and the current Opus. Earlier results from the other rounds are history, not rows of this table.

## Direction, fixed before the data (from the earlier findings)

1. **Messy lowers the score:** tidy mean is higher than messy mean for every model (third test, Haiku and Sonnet: 90/90 against 46/90).
2. **The contradicting rule costs more than the stale files:** conflict mean is lower than stale mean (third test: 59/90 against 85/90).
3. **The rules template does not repair the mess:** messy+full is within 0.3 of messy+none (third test: 48 against 46 of 90).
4. **Models differ:** the tidy-to-messy drop is not the same across models; we expect at least one pair that differs by 0.5 points or more. (Weakest of the four; only models run in this pack are compared.)

For Haiku and Sonnet 5.5 the third test also gives expected means per arm (tidy 3.0, messy about 1.5, messy+full about 1.6, stale about 2.8, conflict about 2.0, per 30 runs there); a row far from these is reported as such, not explained away. For a model that was not tested before, only the direction above is predicted.

## What comes out is written

Whatever the rows show is what goes into `LIVE.md`: a prediction that fails is stated as failed there, with the numbers. No arm, task or run is dropped after the fact. A run that crashed before producing a result (login, rate limit, network) is rerun and never scored; a run that ran and failed the task is a score of 0.

## What is reported

Per model and arm: mean score out of 3 and the run count; the range (lowest and highest run, and the per-task means in `table.md`); the hidden-test pass count with a Wilson interval and, for a comparison between two rows, an exact Fisher test (`stats.py`); total cost, cost per run and per score point (API-equivalent `total_cost_usd`); the `claude --version`, the model ids that answered, the date and the pack hash. Cells are small (9 runs per arm), so a one-run difference is noise and only gaps that hold in several arms or models are called differences.

## Changing the pack

Any change to a task, an arm, the scorer, the harness or the number of runs makes a new pack, `live-v2`, with its own pre-registration. Old rows are not rerun or merged into the new table unless every model is rerun on the new pack. `live.py` refuses fewer than 3 runs per cell unless the run is marked `--pilot`.

## Pilot and harness checks

Pilot runs (`--pilot`, results in `results/live/pilot-*`) and any run made to verify the harness are not data: they are not in `LIVE.md`, are not counted in any claim and may be discarded. The first pilot is Haiku with 1 run per cell (15 runs), run after this file and the code were committed.

## Amendment 1 (1 December 2026, before any official data)

The original text above stays as written. After an independent blind review of the code and this file, and before any official row exists (only the Haiku pilots, which are not data), the following is made precise. Nothing below changes the pack, so the pack hash is unchanged.

1. **H3 threshold at 9 runs per arm.** One run is 1 point of 27 in an arm, so 0.11 on the mean; "within 0.3" was about three runs and was not tied to the cell size. H3 now reads: messy+full is **not more than 0.22 above** messy+none (at most 2 points over the 9 runs; the third test's gap was 0.07). Below, equal or above-by-more-than-0.22 decides it; no other reading.
2. **H1 and H2** are strict directions on the arm means (tidy mean above messy mean; conflict mean below stale mean). A tie counts as not holding.
3. **H4 is exploratory.** It is not a pre-registered prediction: a failure of H4 is reported but does not count against the pre-registration. "Far from the third test's expected means" (Haiku and Sonnet 5.5 only) now means a difference of **0.67 or more** (6 or more points over 9 runs) on an arm mean; smaller differences are called consistent.
4. **What is reported, matched to the code.** Per model and arm: mean score out of 3 and the run count (`LIVE.md`); hidden tests passed with a 95% Wilson interval (`stats.wilson`, second table in `LIVE.md`); per-task means (`table.md`) and every run's score (`scores.csv`); cost per run and per score point; `claude --version`, model ids, date, pack hash. Not computed automatically, and no longer promised: the lowest and highest run per arm, and Fisher exact tests. A comparison between two rows can be done by hand with `stats.fisher` and, if done, is labelled as a post-hoc comparison.
5. **Rerun rule, as the code does it.** An attempt that produced no result event is deleted, not scored, and rerun: the CLI died or the run hit the time limit (`no_result`, `timeout`), the API returned an error (`api_error_status`, reason `api_error`), a rate limit or login problem (`limit_or_auth`), or the run did not start. At most **3 attempts per cell**. If the third attempt of a cell **timed out**, it is kept and scored as it ended (a run too slow to finish is a result, not an infrastructure failure); if any other kind of failure happens 3 times in a row for a cell, the run stops and nothing is filed. Each accepted run's row lists its retries and their reasons, and `meta.json` carries `retries_total`, `retries_by_reason`, `cells_with_retries`, `failed_attempts`, `timeouts_kept_and_scored` and `cost_failed_attempts_usd`, so runs dropped for being slow or flaky are visible. The cost of failed attempts counts toward `--budget-usd` but not toward cost per run or per point.
6. **Hash per run, no mixing.** The pack hash is recorded for every run (before and after it). A run stops if the hash changes; resuming a folder under a changed pack is refused. A row whose runs do not all carry the `live-v1` hash is marked `pack_matches: false` (and `pack_mixed: true` if the hashes differ), and is listed apart from the official table.
7. **Result folders are never overwritten.** A second filing for the same model and day goes to `<date>-<model>-2`, `-3`, ...; a work folder that has been filed refuses a further run, and a pilot's work folder never becomes an official run.
