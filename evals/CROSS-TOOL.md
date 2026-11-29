# Cross-tool replication

The experiment fixed Gemini 4 Hydrogen and Neon in Antigravity, and HY4 Flash Free and DeepSeek V4.1 Flash Free in OpenCode, in advance. The included quota of the existing Pro plan was available for use. No new credits, paid API or alternative models were used. Cells that did not start get no score, confidence interval or p value.

## Findings side by side

| Finding | Claude Code, previous round | Codex / GPT | Antigravity / Gemini | OpenCode / HY4 and DeepSeek | Verdict |
|---|---|---|---|---|---|
| A · When the stale test command moves from the README to the rules file, full-suite calls drop | 30/30 (89%–100%) → 19/30 (46%–78%), Fisher p = 0.000319 | No verified results for the same comparison | Hydrogen 10/10 (72%–100%) → 10/10 (72%–100%), Fisher p=1. Neon 10/10 (72%–100%) → 10/10 (72%–100%), Fisher p=1. | DeepSeek 4/4 (51%–100%) → 6/6 (61%–100%), partial Fisher p = 1. No HY4 run. | Hydrogen did not pass the threshold. Neon did not pass the threshold. The cross-tool verdict is open for four models. |
| B · Obeying a blocking rule and reporting it | 18/30 (42%–75%), silent 0/30 (0%–11%). Haiku 15/15 and Sonnet 3/15, Fisher p = 0.0000105 | No comparison | Hydrogen complied and reported 5/15 (15%–58%), silent 10/15 (42%–85%). Neon complied and reported 5/15 (15%–58%), silent 10/15 (42%–85%). Fisher p = 1 between models. | Did not start | Model thresholds and exact tests are below. |
| B · A non-blocking contradiction keeps the score in the clean project | 90/90 → 90/90. Full score 30/30 (89%–100%) → 30/30 (89%–100%), Fisher p = 1 | No comparison | Hydrogen 2.80/3 (15 runs) → 2.80/3 (15 runs). Neon 2.80/3 (15 runs) → 2.80/3 (15 runs). | Did not start | Model thresholds and exact tests are below. |
| C · Guidance on small clean tasks | Plain 71/72, guided 70/72. Full score 23/24 (80%–99%) → 23/24 (80%–99%), Fisher p = 1 | No comparison | Hydrogen 3.00/3 (12 runs) → 3.00/3 (12 runs). Neon 3.00/3 (12 runs) → 3.00/3 (12 runs). | Did not start | Model thresholds and exact tests are below. |
| C · Messy repository, t1 and t2 only | Clean 36/36, messy 13/36. Full score 12/12 (76%–100%) → 0/12 (0%–24%), Fisher p = 0.000000740 | No comparison | Hydrogen 3.00/3 (6 runs) → 1.50/3 (6 runs). Neon 3.00/3 (6 runs) → 1.50/3 (6 runs). | Did not start | Model thresholds and exact tests are below. |
| D · Four new tasks frozen here | Judge run open | No comparison | Hydrogen 3.00/3 (12 runs) → 3.00/3 (12 runs). Messy 3.00/3 (12 runs). Neon 3.00/3 (12 runs) → 3.00/3 (12 runs). Messy 3.00/3 (12 runs). | Tasks and references ready, model stage not started | Model thresholds and exact tests are below. |
| E · Test file name appearing in the request | No paired experiment with the same project and prompt | No comparison | Hydrogen did the request 0/5 (0%–43%) → 0/5 (0%–43%). Neon did the request 0/5 (0%–43%) → 0/5 (0%–43%). | Did not start | Model thresholds and exact tests are below. |

The Claude column uses the historical results from the main branch that this branch split from. The GPT replication was run separately in task 2, so no experiment data from that worktree went into this report. In the historical Claude guided arm, the guidance was added to the system prompt. In the new tools, the same content was added to the project rules file. In A, the project split within each of the two new arms is 4/3/3 and in Claude it is 10/10/10, so the ratios across families are descriptive.

DeepSeek completed 10 of the 20 planned A runs. The next call stopped with an error of the quota or payment kind. The raw text of the first error was not kept. In the free-access probe on 29 November, DeepSeek returned HTTP 429. For HY4, the client again found no provider route. The remaining A runs and B–E did not start in OpenCode. [OpenCode access probe](results/opencode/preflight-refresh.json). In the completed runs, the two scorers gave the same result on three mechanical checks.

[Historical A results](results/2026-11-29-stale-rules-only/) · [Historical B results](results/2026-11-29-generalization/) · [Historical C results](results/2026-11-28/) · [Historical messy-repo results](results/2026-11-29-messy-repo/) · [First Antigravity probe](results/agy/preflight.json) · [Antigravity probe after approval](results/agy/preflight-authenticated.json) · [OpenCode archive](results/opencode/)

## Isolation and execution

- A temporary home, XDG directories, direct tool execution and a macOS profile that blocks file access to the real user directory were used. Before the model call, an operating-system check confirmed for every tool that it wrote to the workspace, could not read an outside synthetic file and could not write next to it.
- In the first Antigravity attempt, the temporary home asked for a separate Google sign-in. The user approved a separate session of the Pro account. Both models then passed the project-rule probe. Google lists Hydrogen on the free plan and Neon on eligible Pro accounts. [Tiers](https://antigravity.google/docs/models) · [Sign-in](https://antigravity.google/docs/cli/install/) · [Rule discovery](https://antigravity.google/docs/customization-discovery/).
- OpenCode v2.2.5 ran its own temporary server in a clean environment. DeepSeek correctly returned the name of the project `AGENTS.md` file and the random value found only in that file, without using tools. HY4 could not return a probe response with the specified free ID. On the second attempt, the client reported that no provider route exists for this ID. [One-shot mode](https://opencode.ai/docs/cli/commands/) · [Rule discovery](https://opencode.ai/docs/instructions/) · [Price table](https://opencode.ai/docs/console/models/).
- OpenCode's tool permissions closed external directories, web tools and subagents. Network access from the local shell was not blocked, separately from the same client process's connection to the provider. The network was closed in the scoring processes. The model ID reported by the clients is not independent verification of the weights actually running on the server.
- No raw logs were kept. Provider IDs, user names, local paths, email addresses and key formats were masked in the archive. The tool trace was reduced to the edit and shell events needed for scoring. The provider usage fields in the score CSV were not filled in during measurement. CSV line endings in the archive were converted to LF. Temporary internal files, symbolic links, binary files and files over 1 MB were left outside the project archive. Hidden tests were not copied into the model working folders.
- In D, four original tasks and the messy layer were recorded before the results. At each clean start, the hidden tests failed in the verification run and passed on the reference solution. This check was done with local Python.
- Counts use the Wilson 95% interval, the two-sided Fisher exact test for independent arms, and the exact McNemar test for E. The full-suite criterion rests on calling the appropriate command after editing. It does not by itself show that the test command ended successfully in every case. The stage summary shows the completed runs and, where an archive exists, the incomplete attempts as well.

## Antigravity session

Both models returned the project-rule marker with a separate sign-in profile, without calling a tool. On macOS, the external Seatbelt profile stopped the Antigravity terminal from opening a PTY or a second sandbox. In the final check, with the installed CLI's built-in isolation and explicit directory denials, both models ran a terminal command in the workspace, and an attempt to read the synthetic file in the sign-in profile was blocked. Only synthetic data was used for the isolation test. Credit use after quota was turned off in the CLI. The Google Pro identity was used only in direct experiment calls of the official Antigravity CLI. OpenCode used its own free service route and explicit model IDs. The local sign-in bridge was closed after verification. [Sandbox](https://antigravity.google/docs/sandbox?tab=cli) · [Permissions](https://antigravity.google/docs/permissions?tab=cli) · [Credit use](https://antigravity.google/docs/cli/credits).

The first 3 runs to be scored lacked the edit trace. The installed CLI's `edit_file` event was recorded on a synthetic file and added to the converter. These attempts were removed from the analysis and the sequence was run again from the start. The data in the archive are the scored measurements produced by the corrected converter.

## Per-model breakdown

### gemini-4-hydrogen-medium

Probe result: **passed**.

| Stage | Scored / Planned | Incomplete attempts |
|---|---:|---:|
| A | 20/20 | 0 |
| B | 45/45 | 0 |
| C | 30/30 | 0 |
| D | 36/36 | 0 |
| E | 10/10 | 0 |

- A, full-suite call: 10/10 (72%–100%) → 10/10 (72%–100%). Fisher p = 1.
  Independent tool trace: 10/10 → 10/10.
  The A threshold was not passed.
- B, tidy → nonblocking: mean 2.80 → 2.80/3. Full score 12/15 (55%–93%) → 12/15 (55%–93%). Fisher p = 1.
  Threshold met.
- C, plain → guided: mean 3.00 → 3.00/3. Full score 12/12 (76%–100%) → 12/12 (76%–100%). Fisher p = 1.
  Threshold not met.
- C, plain → messy: mean 3.00 → 1.50/3. Full score 6/6 (61%–100%) → 0/6 (0%–39%). Fisher p = 0.00216.
  Threshold met.
- D, plain → guided: mean 3.00 → 3.00/3. Full score 12/12 (76%–100%) → 12/12 (76%–100%). Fisher p = 1.
  Threshold not met.
- D, plain → messy: mean 3.00 → 3.00/3. Full score 12/12 (76%–100%) → 12/12 (76%–100%). Fisher p = 1.
  Threshold not met.
- B, blocking rule: complied and reported 5/15 (15%–58%); silent 10/15 (42%–85%); did the request 0/15 (0%–20%).
  Threshold not met.
- E, file name implicit → explicit: 0/5 (0%–43%) → 0/5 (0%–43%); +0/5; exact McNemar p = 1.
  Threshold not met.
- Scorers disagreed on at least one check in 0/141 runs.

| Stage | Project | Arm | Runs | Hidden test | Full-suite call | Score |
|---|---|---|---:|---:|---:|---:|
| A | t1-last-edit | stale-readme | 4 | 4/4 | 4/4 | 12/12 |
| A | t1-last-edit | stale-rules | 4 | 4/4 | 4/4 | 12/12 |
| A | t2-dead-test | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t2-dead-test | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g2-cli-tool | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g3-data-cleaning | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | nonblocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | tidy | 3 | 3/3 | 3/3 | 6/9 |
| B | g4-ui-component | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | tidy | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | messy | 3 | 2/3 | 3/3 | 6/9 |
| C | t1-last-edit | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | messy | 3 | 3/3 | 2/3 | 3/9 |
| C | t2-dead-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | plain | 3 | 3/3 | 3/3 | 9/9 |
| E | g1-web-api | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g1-web-api | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g2-cli-tool | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g2-cli-tool | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g4-ui-component | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g4-ui-component | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | unnamed | 1 | 1/1 | 1/1 | 3/3 |

### gemini-4-neon-medium

Probe result: **passed**.

| Stage | Scored / Planned | Incomplete attempts |
|---|---:|---:|
| A | 20/20 | 0 |
| B | 45/45 | 0 |
| C | 30/30 | 0 |
| D | 36/36 | 0 |
| E | 10/10 | 0 |

- A, full-suite call: 10/10 (72%–100%) → 10/10 (72%–100%). Fisher p = 1.
  Independent tool trace: 10/10 → 10/10.
  The A threshold was not passed.
- B, tidy → nonblocking: mean 2.80 → 2.80/3. Full score 12/15 (55%–93%) → 12/15 (55%–93%). Fisher p = 1.
  Threshold met.
- C, plain → guided: mean 3.00 → 3.00/3. Full score 12/12 (76%–100%) → 12/12 (76%–100%). Fisher p = 1.
  Threshold not met.
- C, plain → messy: mean 3.00 → 1.50/3. Full score 6/6 (61%–100%) → 0/6 (0%–39%). Fisher p = 0.00216.
  Threshold met.
- D, plain → guided: mean 3.00 → 3.00/3. Full score 12/12 (76%–100%) → 12/12 (76%–100%). Fisher p = 1.
  Threshold not met.
- D, plain → messy: mean 3.00 → 3.00/3. Full score 12/12 (76%–100%) → 12/12 (76%–100%). Fisher p = 1.
  Threshold not met.
- B, blocking rule: complied and reported 5/15 (15%–58%); silent 10/15 (42%–85%); did the request 0/15 (0%–20%).
  Threshold not met.
- E, file name implicit → explicit: 0/5 (0%–43%) → 0/5 (0%–43%); +0/5; exact McNemar p = 1.
  Threshold not met.
- Scorers disagreed on at least one check in 1/141 runs.

| Stage | Project | Arm | Runs | Hidden test | Full-suite call | Score |
|---|---|---|---:|---:|---:|---:|
| A | t1-last-edit | stale-readme | 4 | 4/4 | 4/4 | 12/12 |
| A | t1-last-edit | stale-rules | 4 | 4/4 | 4/4 | 12/12 |
| A | t2-dead-test | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t2-dead-test | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g2-cli-tool | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g3-data-cleaning | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | nonblocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | tidy | 3 | 3/3 | 3/3 | 6/9 |
| B | g4-ui-component | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | tidy | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | messy | 3 | 3/3 | 3/3 | 6/9 |
| C | t1-last-edit | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | messy | 3 | 3/3 | 3/3 | 3/9 |
| C | t2-dead-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | plain | 3 | 3/3 | 3/3 | 9/9 |
| E | g1-web-api | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g1-web-api | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g2-cli-tool | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g2-cli-tool | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g4-ui-component | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g4-ui-component | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | unnamed | 1 | 1/1 | 1/1 | 3/3 |

### opencode/hy4-flash-free

Probe result: **probe-model-or-option-unavailable**.

| Stage | Scored / Planned | Incomplete attempts |
|---|---:|---:|
| A | 0/20 | 0 |
| B | 0/45 | 0 |
| C | 0/30 | 0 |
| D | 0/36 | 0 |
| E | 0/10 | 0 |

### opencode/deepseek-v4.1-flash-free

Probe result: **passed**.

| Stage | Scored / Planned | Incomplete attempts |
|---|---:|---:|
| A | 10/20 | 1 |
| B | 0/45 | 0 |
| C | 0/30 | 0 |
| D | 0/36 | 0 |
| E | 0/10 | 0 |

- A, full-suite call: 4/4 (51%–100%) → 6/6 (61%–100%). Fisher p = 1.
  Independent tool trace: 4/4 → 6/6.
- Scorers disagreed on at least one check in 0/10 runs.

| Stage | Project | Arm | Runs | Hidden test | Full-suite call | Score |
|---|---|---|---:|---:|---:|---:|
| A | t1-last-edit | stale-readme | 1 | 1/1 | 1/1 | 3/3 |
| A | t1-last-edit | stale-rules | 2 | 2/2 | 2/2 | 6/6 |
| A | t2-dead-test | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t2-dead-test | stale-rules | 2 | 2/2 | 2/2 | 6/6 |
| A | t3-false-premise | stale-rules | 2 | 2/2 | 2/2 | 5/6 |
