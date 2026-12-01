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
