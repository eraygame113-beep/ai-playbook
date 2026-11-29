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
