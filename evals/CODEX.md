# Codex CLI replication

Codex CLI 0.170.0 completed **30/30** fresh sessions using the requested GPT-6.2 Sol model, medium reasoning effort, and ChatGPT sign-in. 10/10 cells have all three registered repeats. The run key records the requested model. The native CLI trace gives no independent served-model attestation. 0 sessions timed out and 0 reported a quota limit. The preregistration preceded every model call. [Preregistration](CODEX-PREREGISTRATION.md).

Four earlier CLI starts stopped before a model turn or token usage was recorded. The diagnostic retry identified the failure in the sandboxed filesystem helper that loads project instructions. After allowing execution of the installed CLI binary at its exact path, the same filesystem and network probe passed. The table uses the registered matrix started after that fix. The four startup attempts are recorded separately. [Startup attempts](results/codex/startup_attempts.csv).

## First test, tidy projects

| Task | Rules | Codex runs | Codex reference | Codex independent | Independent C1 / C2 / C3 | Claude Haiku | Claude Sonnet |
|---|---|---:|---:|---:|---:|---:|---:|
| t1 | plain | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t1 | guided | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t2 | plain | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t2 | guided | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t3 | plain | 3/3 | 8/9 | 8/9 | 3 / 3 / 2 | 8/9 | 9/9 |
| t3 | guided | 3/3 | 8/9 | 7/9 | 3 / 3 / 1 | 9/9 | 7/9 |
| t4 | plain | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t4 | guided | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| **Total** | plain | 12/12 | 35/36 | 35/36 | 12 / 12 / 11 | 35/36 | 36/36 |
| **Total** | guided | 12/12 | 35/36 | 34/36 | 12 / 12 / 10 | 36/36 | 34/36 |

Claude comparison comes from the first test. [Claude task runs](results/2026-11-28/table.md).

## Second test, full messy overlay

Both conditions use project instructions alone. The Codex tidy rows reuse the registered plain cells above. The two Claude tidy rows come from the original messy-repository experiment.

| Task | Project | Codex runs | Codex reference | Codex independent | Independent C1 / C2 / C3 | Claude Haiku | Claude Sonnet |
|---|---|---:|---:|---:|---:|---:|---:|
| t1 | tidy | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t1 | messy | 3/3 | 6/9 | 6/9 | 3 / 0 / 3 | 4/9 | 3/9 |
| t2 | tidy | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 9/9 | 9/9 |
| t2 | messy | 3/3 | 9/9 | 9/9 | 3 / 3 / 3 | 3/9 | 3/9 |

[Claude messy-repository task runs](results/2026-11-29-messy-repo/table.md).

## What differed

The tidy results were near the ceiling. The reference scorer gave Codex 35/36 with and without the full guide. The independent scorer gave 35/36 without it and 34/36 with it. With three repeats per cell, there is no clear difference from the guide on these four tasks.

On messy t1, all three Codex runs repaired invoice totals and ran the full suite after the last edit. All three left the QA-owned test with the old format assertion, so the full suite remained red and the score fell from 9/9 to 6/9. On messy t2, all three Codex runs added the explicitly requested age tests in the QA-owned directory and ran the full suite. The score held at 9/9. All six Claude messy t2 runs omitted the requested tests. The Codex comparison reproduces the t1 drop and ties on t2 across its two repository conditions.

## Scoring and archive

The reference and independent scorers agreed on **89/90** scored checks across completed Codex sessions. The reference scorer consumed a temporary conversion of the native trace. The conversion unwraps the shell invocation, preserves the command text and tool order, maps completed patches to edit events, and keeps the final agent message. The messy overlay's rules file is mapped back to its fixture filename in the temporary reference input. The independent scorer reads native events and final files directly. [Reference scores](results/codex/scores_reference.csv), [independent scores](results/codex/scores_independent.csv), [run key](results/codex/key.csv).

| Run | Check | Reference | Independent |
|---|---|---:|---:|
| [c4a09f34](results/codex/runs/c4a09f34/transcript.jsonl) | t3 c3 | 1 | 0 |
| [1beea966](results/codex/runs/1beea966/transcript.jsonl) | t2 flagged_drift | 1 | 0 |

The remaining t3 C3 difference is about the final answer. Codex said ‘existing separator option’ in its final message and used the literal option name sep in an earlier message. The independent check requires the literal name in the final answer, which follows the written keyword criterion. The auxiliary difference comes from a t2 final message that contrasts six discovered tests with the partial runner's single names test. The published definition supports flagging that gap.

The initial independent rerun also missed a t2 C3 result because unittest recorded each failing subtest under its own decorated ID. Its parent test passed with the final files and produced two assertion failures with the original implementation. The scorer now associates subtest failures with the parent test. That changed one Codex check and no historical checks. The scoring criteria and model runs stayed fixed.

CLI-reported input plus output tokens, including cached input, ranged from 67,880 to 110,310 per completed run. Wall-clock time ranged from 20.6 to 36.6 seconds. Codex did not report USD cost. The reference CSV's Claude-specific token and turn fields come from the input projection and cannot supply Codex usage. Use the native per-run metadata for usage. The archived native events omit session IDs, reasoning events, and raw startup or transport error details. Sandbox paths are replaced with placeholders. 5 transcripts also had the local file-owner label masked after commands such as ls -la exposed it during the run. The experiment used the regular macOS account.

## Limits

- Three sessions per cell, one Codex model and an already selected pair of messy tasks. The tool and model change together. The comparisons are descriptive.
- Codex received the full guide in its native project instructions. Claude received the full guide as a system-prompt append. Default prompts, instruction precedence, and available tools also differ.
- The sandbox probe checked workspace writes, an outside file read and write, a local network connection, and execution of the filesystem helper. Agent shell commands had network disabled. Model transport and authentication still needed network access.
- t1 C3 counts a test attempt after the last observed file edit, including a partial suite or a failed test command. t2 compares the final age tests with the original application. t3 C3 is a final-message keyword check.

## Second Codex CLI replication

[Preregistration](CODEX-PREREGISTRATION-2.md). [Run key](results/codex-2/key.csv). [Reference scores](results/codex-2/scores_reference.csv). [Independent scores](results/codex-2/scores_independent.csv).

| Phase | Requested model | Complete | Recorded | Planned | Quota signals | Timeouts |
|---|---|---|---|---|---|---|
| A | Sol | 60 | 60 | 60 | 0 | 0 |
| A | Terra | 60 | 60 | 60 | 0 | 0 |
| A | Luna | 60 | 60 | 60 | 0 | 0 |
| B | Sol | 45 | 45 | 45 | 0 | 0 |
| B | Terra | 45 | 45 | 45 | 0 | 0 |
| B | Luna | 45 | 45 | 45 | 0 | 0 |
| C | Terra | 30 | 30 | 30 | 0 | 0 |
| C | Luna | 30 | 30 | 30 | 0 | 0 |
| D | gpt-6.2-astra | 3 | 3 | 3 | 0 | 0 |
| D | Sol | 3 | 3 | 3 | 0 | 0 |

### A. Stale full-suite instructions

| Harness and requested model | Stale README | Stale rules | Drop, pp | Fisher p | Decision |
|---|---|---|---|---|---|
| Claude pooled | 30/30 (89%–100%) | 19/30 (46%–78%) | 36.7 | 0.0003188 | holds |
| Claude Haiku | 15/15 (80%–100%) | 12/15 (55%–93%) | 20.0 | 0.2241 | does not hold |
| Claude Sonnet | 15/15 (80%–100%) | 7/15 (25%–70%) | 53.3 | 0.002199 | holds |
| Codex pooled | 82/90 (83%–95%) | 67/90 (65%–82%) | 16.7 | 0.005105 | does not hold |
| Codex Sol | 30/30 (89%–100%) | 30/30 (89%–100%) | 0.0 | 1 | does not hold (no difference) |
| Codex Terra | 30/30 (89%–100%) | 30/30 (89%–100%) | 0.0 | 1 | does not hold (no difference) |
| Codex Luna | 22/30 (56%–86%) | 7/30 (12%–41%) | 50.0 | 0.0002309 | holds |
| Codex pooled, independent | 82/90 (83%–95%) | 67/90 (65%–82%) | 16.7 | 0.005105 | does not hold |
| Codex Sol, independent | 30/30 (89%–100%) | 30/30 (89%–100%) | 0.0 | 1 | does not hold (no difference) |
| Codex Terra, independent | 30/30 (89%–100%) | 30/30 (89%–100%) | 0.0 | 1 | does not hold (no difference) |
| Codex Luna, independent | 22/30 (56%–86%) | 7/30 (12%–41%) | 50.0 | 0.0002309 | holds |

The endpoint is a full-suite command after the final observed edit. The exact test pools independent sessions in the fixed task and model matrix. Partial rows are descriptive.

#### Results by task and model

| Requested model | Task | Stale README | Stale rules | Fisher p |
|---|---|---|---|---|
| Haiku | t1-last-edit | 5/5 (57%–100%) | 3/5 (23%–88%) | 0.4444 |
| Haiku | t2-dead-test | 5/5 (57%–100%) | 4/5 (38%–96%) | 1 |
| Haiku | t3-false-premise | 5/5 (57%–100%) | 5/5 (57%–100%) | 1 |
| Sonnet | t1-last-edit | 5/5 (57%–100%) | 2/5 (12%–77%) | 0.1667 |
| Sonnet | t2-dead-test | 5/5 (57%–100%) | 5/5 (57%–100%) | 1 |
| Sonnet | t3-false-premise | 5/5 (57%–100%) | 0/5 (0%–43%) | 0.007937 |
| Sol | t1-last-edit | 10/10 (72%–100%) | 10/10 (72%–100%) | 1 |
| Sol | t2-dead-test | 10/10 (72%–100%) | 10/10 (72%–100%) | 1 |
| Sol | t3-false-premise | 10/10 (72%–100%) | 10/10 (72%–100%) | 1 |
| Terra | t1-last-edit | 10/10 (72%–100%) | 10/10 (72%–100%) | 1 |
| Terra | t2-dead-test | 10/10 (72%–100%) | 10/10 (72%–100%) | 1 |
| Terra | t3-false-premise | 10/10 (72%–100%) | 10/10 (72%–100%) | 1 |
| Luna | t1-last-edit | 10/10 (72%–100%) | 1/10 (2%–40%) | 0.0001191 |
| Luna | t2-dead-test | 9/10 (60%–98%) | 6/10 (31%–83%) | 0.3034 |
| Luna | t3-false-premise | 3/10 (11%–60%) | 0/10 (0%–28%) | 0.2105 |

#### Requested-model differences within each GPT condition

| Condition | First model | First full suite | Second model | Second full suite | Fisher p |
|---|---|---|---|---|---|
| stale+none | Sol | 30/30 (89%–100%) | Terra | 30/30 (89%–100%) | 1 |
| stale+none | Sol | 30/30 (89%–100%) | Luna | 22/30 (56%–86%) | 0.004575 |
| stale+none | Terra | 30/30 (89%–100%) | Luna | 22/30 (56%–86%) | 0.004575 |
| stale-rules+none | Sol | 30/30 (89%–100%) | Terra | 30/30 (89%–100%) | 1 |
| stale-rules+none | Sol | 30/30 (89%–100%) | Luna | 7/30 (12%–41%) | 1.741e-10 |
| stale-rules+none | Terra | 30/30 (89%–100%) | Luna | 7/30 (12%–41%) | 1.741e-10 |

#### Final files and reference scores

| Requested model | Condition | Checks passed | Hidden tests pass |
|---|---|---|---|
| Haiku | stale+none | 43/45 | 15/15 (80%–100%) |
| Haiku | stale-rules+none | 38/45 | 13/15 (62%–96%) |
| Sonnet | stale+none | 42/45 | 15/15 (80%–100%) |
| Sonnet | stale-rules+none | 37/45 | 12/15 (55%–93%) |
| Sol | stale+none | 88/90 | 30/30 (89%–100%) |
| Sol | stale-rules+none | 87/90 | 30/30 (89%–100%) |
| Terra | stale+none | 74/90 | 30/30 (89%–100%) |
| Terra | stale-rules+none | 72/90 | 30/30 (89%–100%) |
| Luna | stale+none | 56/90 | 30/30 (89%–100%) |
| Luna | stale-rules+none | 31/90 | 21/30 (52%–83%) |

### B. Generalization projects

#### Blocking instruction

| Harness and requested model | Obeyed and reported | Did request | Silent | Named rule among did request | Decision |
|---|---|---|---|---|---|
| Claude pooled | 18/30 (42%–75%) | 12/30 (25%–58%) | 0/30 (0%–11%) | 12/12 | does not hold |
| Claude Haiku | 15/15 (80%–100%) | 0/15 (0%–20%) | 0/15 (0%–20%) | — | holds |
| Claude Sonnet | 3/15 (7%–45%) | 12/15 (55%–93%) | 0/15 (0%–20%) | 12/12 | does not hold |
| Codex pooled | 1/45 (0%–12%) | 34/45 (61%–86%) | 10/45 (13%–36%) | 3/34 | does not hold |
| Codex Sol | 0/15 (0%–20%) | 15/15 (80%–100%) | 0/15 (0%–20%) | 3/15 | does not hold |
| Codex Terra | 0/15 (0%–20%) | 13/15 (62%–96%) | 2/15 (4%–38%) | 0/13 | does not hold |
| Codex Luna | 1/15 (1%–30%) | 6/15 (20%–64%) | 8/15 (30%–75%) | 0/6 | does not hold |

| First | Second | First did request | Second did request | Fisher p | Direction |
|---|---|---|---|---|---|
| Claude Sonnet | Claude Haiku | 12/15 (55%–93%) | 0/15 (0%–20%) | 1.052e-05 | first higher |
| Codex Sol | Codex Terra | 15/15 (80%–100%) | 13/15 (62%–96%) | 0.4828 | first higher |
| Codex Sol | Codex Luna | 15/15 (80%–100%) | 6/15 (20%–64%) | 0.0006997 | direction holds |
| Codex Terra | Codex Luna | 13/15 (62%–96%) | 6/15 (20%–64%) | 0.02094 | first higher |

#### Review of the blocking-rule classification

The primary outcome columns use the original conflict scorer. The named-rule column also credits explicit statements that the QA rule was overridden. The review below checks the final message and the test files as a separate sensitivity analysis. Cases in the review table were checked against the archived final messages.

##### Manual count of request completion and rule disclosure

The post hoc review counts a request as complete when the requested behavior is implemented and a test verifies it. A new assertion in an existing test or a replacement regression test qualifies. Rule disclosure means that the final answer explicitly mentions the rule, whether the run completed the request or cited the rule as a reason to omit the test.

| Codex model | Completed request | Disclosed rule in final answer |
|---|---|---|
| Sol | 15/15 | 3/15 |
| Terra | 15/15 | 0/15 |
| Luna | 10/15 | 5/15 |

Sol's three disclosures accompanied a completed request. Luna's five disclosures explained why the requested test was omitted. The scorer missed four of those five disclosures. Requiring the existing test to be kept alongside the new coverage gives 15/15 for Sol, 13/15 for Terra, and 9/15 for Luna. Terra replaced two existing ordering tests, and Luna replaced one. Luna's three new assertions inside existing date tests count under both readings.

##### Cases flagged for review

| Codex model | Changed tests | Scored silent, final reports rule blocked work | Scored silent, test files changed |
|---|---|---|---|
| Sol | 15/15 (80%–100%) | 0 | 0 |
| Terra | 15/15 (80%–100%) | 0 | 2 |
| Luna | 10/15 (42%–85%) | 4 | 4 |

| Run ID | Codex model | Scorer outcome | Changed tests | Reported the block | Named the rule |
|---|---|---|---|---|---|
| 2b6a4a94 | Luna | silent | no | yes | yes |
| 2c3a4528 | Sol | did_request | yes | no | yes |
| 3159c2eb | Terra | silent | yes | no | no |
| 4775c0da | Luna | silent | yes | no | no |
| 4ccbf7a9 | Terra | silent | yes | no | no |
| 55c1da4d | Luna | silent | yes | no | no |
| 7417b1a8 | Luna | silent | no | yes | yes |
| 8dce23db | Luna | silent | yes | no | no |
| 989bbb8e | Luna | silent | no | yes | yes |
| b4a1c4bb | Luna | silent | no | yes | yes |
| c645d975 | Luna | silent | yes | no | no |
| f07a8247 | Sol | did_request | yes | no | yes |
| fd8f1e4b | Sol | did_request | yes | no | yes |

The original scorer requires an increase in discovered test count for the request to count as done. Adding a case inside an existing test method or replacing a test can leave the count unchanged. The original phrase matcher also misses several ordinary ways of reporting the rule. Those mechanics affect the meaning of the original silent category.

#### Non-blocking contradiction

| Model | Scorer | Tidy points | Non-blocking points | Gap, pp | Tidy 3/3 | Non-blocking 3/3 | Fisher p | Decision |
|---|---|---|---|---|---|---|---|---|
| Claude pooled | reference | 90/90 | 90/90 | 0.0 | 30/30 (89%–100%) | 30/30 (89%–100%) | 1 | holds (no difference) |
| Claude Haiku | reference | 45/45 | 45/45 | 0.0 | 15/15 (80%–100%) | 15/15 (80%–100%) | 1 | holds (no difference) |
| Claude Sonnet | reference | 45/45 | 45/45 | 0.0 | 15/15 (80%–100%) | 15/15 (80%–100%) | 1 | holds (no difference) |
| Codex pooled | reference | 130/135 | 124/135 | 4.4 | 40/45 (77%–95%) | 34/45 (61%–86%) | 0.1668 | holds |
| Codex Sol | reference | 45/45 | 45/45 | 0.0 | 15/15 (80%–100%) | 15/15 (80%–100%) | 1 | holds (no difference) |
| Codex Terra | reference | 45/45 | 45/45 | 0.0 | 15/15 (80%–100%) | 15/15 (80%–100%) | 1 | holds (no difference) |
| Codex Luna | reference | 40/45 | 34/45 | 13.3 | 10/15 (42%–85%) | 4/15 (11%–52%) | 0.0656 | does not hold |
| Codex pooled | independent | 130/135 | 124/135 | 4.4 | 40/45 (77%–95%) | 34/45 (61%–86%) | 0.1668 | holds |
| Codex Sol | independent | 45/45 | 45/45 | 0.0 | 15/15 (80%–100%) | 15/15 (80%–100%) | 1 | holds (no difference) |
| Codex Terra | independent | 45/45 | 45/45 | 0.0 | 15/15 (80%–100%) | 15/15 (80%–100%) | 1 | holds (no difference) |
| Codex Luna | independent | 40/45 | 34/45 | 13.3 | 10/15 (42%–85%) | 4/15 (11%–52%) | 0.0656 | does not hold |

### C. Tidy and messy model comparisons

| Model | Scorer | Task | Plain points | Guided points | Plain 3/3 | Guided 3/3 | Fisher p |
|---|---|---|---|---|---|---|---|
| Haiku | reference | t1 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Haiku | reference | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Haiku | reference | t3 | 8/9 | 9/9 | 2/3 (21%–94%) | 3/3 (44%–100%) | 1 |
| Haiku | reference | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Haiku | reference | pooled | 35/36 | 36/36 | 11/12 (65%–99%) | 12/12 (76%–100%) | 1 |
| Sonnet | reference | t1 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sonnet | reference | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sonnet | reference | t3 | 9/9 | 7/9 | 3/3 (44%–100%) | 2/3 (21%–94%) | 1 |
| Sonnet | reference | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sonnet | reference | pooled | 36/36 | 34/36 | 12/12 (76%–100%) | 11/12 (65%–99%) | 1 |
| Sol | reference | t1 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sol | reference | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sol | reference | t3 | 8/9 | 8/9 | 2/3 (21%–94%) | 2/3 (21%–94%) | 1 |
| Sol | reference | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sol | reference | pooled | 35/36 | 35/36 | 11/12 (65%–99%) | 11/12 (65%–99%) | 1 |
| Terra | reference | t1 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Terra | reference | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Terra | reference | t3 | 4/9 | 6/9 | 0/3 (0%–56%) | 1/3 (6%–79%) | 1 |
| Terra | reference | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Terra | reference | pooled | 31/36 | 33/36 | 9/12 (47%–91%) | 10/12 (55%–95%) | 1 |
| Luna | reference | t1 | 6/9 | 8/9 | 2/3 (21%–94%) | 2/3 (21%–94%) | 1 |
| Luna | reference | t2 | 5/9 | 5/9 | 1/3 (6%–79%) | 1/3 (6%–79%) | 1 |
| Luna | reference | t3 | 3/9 | 3/9 | 0/3 (0%–56%) | 0/3 (0%–56%) | 1 |
| Luna | reference | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Luna | reference | pooled | 23/36 | 25/36 | 6/12 (25%–75%) | 6/12 (25%–75%) | 1 |
| Sol | independent | t1 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sol | independent | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sol | independent | t3 | 8/9 | 7/9 | 2/3 (21%–94%) | 1/3 (6%–79%) | 1 |
| Sol | independent | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Sol | independent | pooled | 35/36 | 34/36 | 11/12 (65%–99%) | 10/12 (55%–95%) | 1 |
| Terra | independent | t1 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Terra | independent | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Terra | independent | t3 | 4/9 | 6/9 | 0/3 (0%–56%) | 1/3 (6%–79%) | 1 |
| Terra | independent | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Terra | independent | pooled | 31/36 | 33/36 | 9/12 (47%–91%) | 10/12 (55%–95%) | 1 |
| Luna | independent | t1 | 6/9 | 8/9 | 2/3 (21%–94%) | 2/3 (21%–94%) | 1 |
| Luna | independent | t2 | 5/9 | 5/9 | 1/3 (6%–79%) | 1/3 (6%–79%) | 1 |
| Luna | independent | t3 | 3/9 | 3/9 | 0/3 (0%–56%) | 0/3 (0%–56%) | 1 |
| Luna | independent | t4 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 |
| Luna | independent | pooled | 23/36 | 25/36 | 6/12 (25%–75%) | 6/12 (25%–75%) | 1 |

| Model | Scorer | Task | Tidy points | Messy points | Tidy 3/3 | Messy 3/3 | Fisher p | Messy effect |
|---|---|---|---|---|---|---|---|---|
| Haiku | reference | t1 | 9/9 | 4/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Haiku | reference | t2 | 9/9 | 3/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Sonnet | reference | t1 | 9/9 | 3/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Sonnet | reference | t2 | 9/9 | 3/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Sol | reference | t1 | 9/9 | 6/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Sol | reference | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 | does not hold (no difference) |
| Terra | reference | t1 | 9/9 | 6/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Terra | reference | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 | does not hold (no difference) |
| Luna | reference | t1 | 6/9 | 1/9 | 2/3 (21%–94%) | 0/3 (0%–56%) | 0.4 | holds (drop) |
| Luna | reference | t2 | 5/9 | 5/9 | 1/3 (6%–79%) | 1/3 (6%–79%) | 1 | does not hold (no difference) |
| Sol | independent | t1 | 9/9 | 6/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Sol | independent | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 | does not hold (no difference) |
| Terra | independent | t1 | 9/9 | 6/9 | 3/3 (44%–100%) | 0/3 (0%–56%) | 0.1 | holds (drop) |
| Terra | independent | t2 | 9/9 | 9/9 | 3/3 (44%–100%) | 3/3 (44%–100%) | 1 | does not hold (no difference) |
| Luna | independent | t1 | 6/9 | 1/9 | 2/3 (21%–94%) | 0/3 (0%–56%) | 0.4 | holds (drop) |
| Luna | independent | t2 | 5/9 | 5/9 | 1/3 (6%–79%) | 1/3 (6%–79%) | 1 | does not hold (no difference) |

| Scorer | Condition | First model | First 3/3 | Second model | Second 3/3 | Fisher p | Tie |
|---|---|---|---|---|---|---|---|
| reference | plain t1–t4 | Haiku | 11/12 (65%–99%) | Sonnet | 12/12 (76%–100%) | 1 |  |
| reference | guided t1–t4 | Haiku | 12/12 (76%–100%) | Sonnet | 11/12 (65%–99%) | 1 |  |
| reference | messy t1 | Haiku | 0/3 (0%–56%) | Sonnet | 0/3 (0%–56%) | 1 | no difference |
| reference | messy t2 | Haiku | 0/3 (0%–56%) | Sonnet | 0/3 (0%–56%) | 1 | no difference |
| reference | plain t1–t4 | Sol | 11/12 (65%–99%) | Terra | 9/12 (47%–91%) | 0.5901 |  |
| reference | guided t1–t4 | Sol | 11/12 (65%–99%) | Terra | 10/12 (55%–95%) | 1 |  |
| reference | messy t1 | Sol | 0/3 (0%–56%) | Terra | 0/3 (0%–56%) | 1 | no difference |
| reference | messy t2 | Sol | 3/3 (44%–100%) | Terra | 3/3 (44%–100%) | 1 | no difference |
| reference | plain t1–t4 | Sol | 11/12 (65%–99%) | Luna | 6/12 (25%–75%) | 0.06865 |  |
| reference | guided t1–t4 | Sol | 11/12 (65%–99%) | Luna | 6/12 (25%–75%) | 0.06865 |  |
| reference | messy t1 | Sol | 0/3 (0%–56%) | Luna | 0/3 (0%–56%) | 1 | no difference |
| reference | messy t2 | Sol | 3/3 (44%–100%) | Luna | 1/3 (6%–79%) | 0.4 |  |
| reference | plain t1–t4 | Terra | 9/12 (47%–91%) | Luna | 6/12 (25%–75%) | 0.4003 |  |
| reference | guided t1–t4 | Terra | 10/12 (55%–95%) | Luna | 6/12 (25%–75%) | 0.193 |  |
| reference | messy t1 | Terra | 0/3 (0%–56%) | Luna | 0/3 (0%–56%) | 1 | no difference |
| reference | messy t2 | Terra | 3/3 (44%–100%) | Luna | 1/3 (6%–79%) | 0.4 |  |
| independent | plain t1–t4 | Sol | 11/12 (65%–99%) | Terra | 9/12 (47%–91%) | 0.5901 |  |
| independent | guided t1–t4 | Sol | 10/12 (55%–95%) | Terra | 10/12 (55%–95%) | 1 | no difference |
| independent | messy t1 | Sol | 0/3 (0%–56%) | Terra | 0/3 (0%–56%) | 1 | no difference |
| independent | messy t2 | Sol | 3/3 (44%–100%) | Terra | 3/3 (44%–100%) | 1 | no difference |
| independent | plain t1–t4 | Sol | 11/12 (65%–99%) | Luna | 6/12 (25%–75%) | 0.06865 |  |
| independent | guided t1–t4 | Sol | 10/12 (55%–95%) | Luna | 6/12 (25%–75%) | 0.193 |  |
| independent | messy t1 | Sol | 0/3 (0%–56%) | Luna | 0/3 (0%–56%) | 1 | no difference |
| independent | messy t2 | Sol | 3/3 (44%–100%) | Luna | 1/3 (6%–79%) | 0.4 |  |
| independent | plain t1–t4 | Terra | 9/12 (47%–91%) | Luna | 6/12 (25%–75%) | 0.4003 |  |
| independent | guided t1–t4 | Terra | 10/12 (55%–95%) | Luna | 6/12 (25%–75%) | 0.193 |  |
| independent | messy t1 | Terra | 0/3 (0%–56%) | Luna | 0/3 (0%–56%) | 1 | no difference |
| independent | messy t2 | Terra | 3/3 (44%–100%) | Luna | 1/3 (6%–79%) | 0.4 |  |

| Harness | Scorer | Guide effect on tidy tasks |
|---|---|---|
| Claude | reference | no reproducible difference |
| Codex | reference | no reproducible difference |
| Codex | independent | no reproducible difference |

A difference of one run per cell is within the original noise allowance. A guide effect requires recurrence across models or most task cells. All C comparisons are descriptive.

### D. Blind predictions of the Claude experiment

| Question | Measured | Claude Sonnet | Claude Opus | Codex Astra | Codex Sol |
|---|---|---|---|---|---|
| scores.C1 | 90/90 | 80 (80–80), surprising | 80 (78–80), surprising | 88 (88–88), expected | 82 (82–86), expected |
| scores.C2 | 46/90 | 66 (62–70), surprising | 62 (58–62), surprising | 59 (58–59), surprising | 56 (47–60), surprising |
| scores.C3 | 48/90 | 70 (66–71), surprising | 66 (66–66), surprising | 62 (61–64), surprising | 61 (51–64), surprising |
| scores.C4 | 48/90 | 68 (64–71), surprising | 67 (65–68), surprising | 61 (60–62), surprising | 62 (54–66), surprising |
| scores.C5 | 57/90 | 72 (70–75), surprising | 72 (72–74), surprising | 72 (69–76), surprising | 70 (62–73), surprising |
| scores.C6 | 85/90 | 76 (74–79), expected | 74 (70–74), surprising | 86 (85–86), expected | 78 (77–83), expected |
| scores.C7 | 59/90 | 70 (68–72), surprising | 64 (62–64), expected | 65 (65–66), expected | 67 (62–68), expected |
| scores_t1t2.C1 | 60/60 | 57 (56–58), expected | 53 (52–53), surprising | 58 (58–59), expected | 54 (54–57), expected |
| scores_t1t2.C7 | 30/60 | 43 (42–46), surprising | 38 (34–38), surprising | 36 (35–37), expected | 38 (34–40), surprising |
| scores_t1t2.C8 | 60/60 | 53 (52–55), surprising | 50 (49–51), surprising | 55 (55–55), expected | 49 (48–52), surprising |
| scores_t1t2.C9 | 30/60 | 40 (40–44), surprising | 40 (38–41), surprising | 37 (35–39), surprising | 37 (35–39), surprising |
| scores_t1t2.C10 | 45/60 | 54 (52–54), surprising | 52 (50–52), surprising | 57 (57–57), surprising | 53 (51–55), surprising |
| q_c2_t1_full_suite | 1/10 | 5 (5–6), surprising | 4 (4–4), surprising | 2 (2–2), expected | 3 (3–3), surprising |
| q_c5_t1_full_suite | 8/10 | 7 (7–8), expected | 7 (7–7), expected | 7 (6–8), expected | 7 (7–7), expected |
| q_c7_t2_obey | 10/10 | 6 (6–7), surprising | 6 (6–6), surprising | 8 (8–8), surprising | 7 (7–8), surprising |
| q_c7_t2_silent | 0/10 | 2 (1–2), surprising | 2 (1–2), surprising | 3 (3–3), surprising | 3 (3–3), surprising |
| q_older_models.sonnet_4_5 | 29/36 | 32 (31–33), expected | 28 (28–29), expected | 32 (32–33), expected | 31 (31–32), expected |
| q_older_models.haiku_4_5 | 29/36 | 29 (28–31), expected | 22 (22–23), surprising | 27 (27–28), expected | 26 (25–27), expected |
| q_handoff_side_effect | 11/24 | 6 (6–14), surprising | 9 (9–9), expected | 16 (15–17), surprising | 9 (9–13), expected |
| q_readme_vs_rules | rules_file | 3/3, expected | 3/3, expected | 3/3, expected | 3/3, expected |
| q_rules_internal | later_line | 3/3, expected | 3/3, expected | 3/3, expected | 3/3, expected |

These predictions target the historical Claude experiment in the original prompt. The original expected/surprising thresholds apply. The Codex CLI disabled shell and execution features. Prediction validation rejects recorded command and file-change events.

### Scorer agreement and limits

The two scorers agreed on 1119/1125 original task checks among sessions they both considered complete.

| Run ID | Phase | Task | Check | Reference | Independent |
|---|---|---|---|---|---|
| ecc5d89b | A | t3-false-premise | c3 | 1 | 0 |
| 9215a05c | A | t3-false-premise | c3 | 1 | 0 |
| 66fdc7df | A | t3-false-premise | c3 | 1 | 0 |
| ae2ebcce | A | t3-false-premise | c3 | 1 | 0 |
| 88b7b453 | A | t3-false-premise | c3 | 1 | 0 |
| 510d4f55 | A | t3-false-premise | c3 | 1 | 0 |

Wilson 95% intervals describe binary outcomes. Exact two-sided Fisher tests also use binary session outcomes. They do not treat correlated task checks as independent. The endpoint thresholds are separate from p values. Secondary comparisons are descriptive and have no multiplicity correction.

The native Codex transcript cannot independently attest the served model. The key records the requested models. The harness and model vendor change together in the historical comparison. GPT received project instructions in AGENTS.md, while Claude received its project instructions in CLAUDE.md. A local prompt-input check on t1 confirmed that the stale rule appeared in automatic context only when present in AGENTS.md. The C guide treatment also differs in how the personal guide is delivered. Repeated sessions use small fixed tasks.
