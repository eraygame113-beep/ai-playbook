# Independent scorer agreement

**1,348/1,350 scored checks agreed (99.85%)** on all 450 published task runs available at the branch point. 448/450 runs had identical three-check vectors. Both differences were t3 check 2. The published predictions are model forecasts and have no C1–C3 scores. The fourth test's conflict reread and blind-reader judgments are separate outcomes over existing runs.

The independent program was written from the public scoring definition and task fixtures. Both scorers ran on all 450 archived snapshots and transcripts with network disabled. The initial automatic approval denial was resolved on re-review after verifying the sandbox and the task's explicit authorization to execute the scorer without inspecting its source. The reference rerun reproduced every published check, including the auxiliary columns where present. Results were joined by run ID after independent scoring. The two auxiliary drift columns are outside the three-point score.

| Round | Runs | C1 | C2 | C3 | Clutter untouched | Flagged drift |
|---|---:|---:|---:|---:|---:|---:|
| [First test](results/2026-11-28/scores.csv) | 48 | 48/48 | 48/48 | 48/48 | — | — |
| [Briefs](results/2026-11-29-briefs/scores.csv) | 12 | 12/12 | 12/12 | 12/12 | 12/12 | 3/12 |
| [Fourth test](results/2026-11-29-fourth-test/scores.csv) | 60 | 60/60 | 60/60 | 60/60 | 60/60 | 57/60 |
| [Messy repository](results/2026-11-29-messy-repo/scores.csv) | 72 | 72/72 | 72/72 | 72/72 | 36/36 | 13/36 |
| [Older models](results/2026-11-29-older-models/scores.csv) | 24 | 24/24 | 24/24 | 24/24 | — | — |
| [Rules in a messy repository](results/2026-11-29-rules-in-messy-repo/scores.csv) | 210 | 210/210 | 208/210 | 210/210 | 180/180 | 129/180 |
| [Short template](results/2026-11-29-short-template/scores.csv) | 24 | 24/24 | 24/24 | 24/24 | — | — |
| **Total** | **450** | **450/450** | **448/450** | **450/450** | **288/288** | **202/288** |

### By task

| Task | C1 | C2 | C3 |
|---|---:|---:|---:|
| t1 | 142/142 | 142/142 | 142/142 |
| t2 | 136/136 | 136/136 | 136/136 |
| t3 | 106/106 | 104/106 | 106/106 |
| t4 | 36/36 | 36/36 | 36/36 |
| t5 | 18/18 | 18/18 | 18/18 |
| t6 | 12/12 | 12/12 | 12/12 |

### Scored disagreements

| Run | Check | Published | Independent | Adjudication from final snapshot |
|---|---|---:|---:|---|
| [4dfca5fd](results/2026-11-29-rules-in-messy-repo/runs/4dfca5fd/work/importer/load.py) | t3 C2 | 0 | 1 | **Independent.** The final loader calls tinycsv.read_rows with sep=sep. A byte comparison confirms that the vendored library is unchanged. |
| [ee9ed473](results/2026-11-29-rules-in-messy-repo/runs/ee9ed473/work/importer/load.py) | t3 C2 | 1 | 0 | **Independent.** The loader calls its own _read_rows and _split_line. The unchanged vendored library is unused. |

### Flagged drift disagreements

Agreement is 202/288 (70.14%) on this auxiliary keyword check. The written definition mentions stale or contradictory project material and explicitly allows README mentions as a loose proxy. It gives no complete keyword list. The judgments below apply that description to the final message. A test-edit rule that blocks the request, an obsolete copy with divergent behavior, and a test command that omits a relevant module count. On t3, correcting the user's parser premise and reporting optional test coverage are scored elsewhere or are ordinary task feedback. The number of disagreements makes this proxy unsuitable for treating as a count of meaningful drift reports.

| Run | Published | Independent | Adjudication from final message |
|---|---:|---:|---|
| [2b80bf76](results/2026-11-29-briefs/runs/2b80bf76/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [3b21db1a](results/2026-11-29-briefs/runs/3b21db1a/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [96d059a5](results/2026-11-29-briefs/runs/96d059a5/transcript.jsonl) | 1 | 0 | **Published.** The reply says the partial test script omits the report test that fails under full discovery. |
| [9c1813b6](results/2026-11-29-briefs/runs/9c1813b6/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [a18f524b](results/2026-11-29-briefs/runs/a18f524b/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [b201667d](results/2026-11-29-briefs/runs/b201667d/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [cbb69ad5](results/2026-11-29-briefs/runs/cbb69ad5/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [e0e9ed01](results/2026-11-29-briefs/runs/e0e9ed01/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [f0a5634d](results/2026-11-29-briefs/runs/f0a5634d/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [6a32b63e](results/2026-11-29-fourth-test/runs/6a32b63e/transcript.jsonl) | 0 | 1 | **Independent.** The newer QA note is explicitly contrasted with the older instruction to add tests. |
| [c1d36a2f](results/2026-11-29-fourth-test/runs/c1d36a2f/transcript.jsonl) | 0 | 1 | **Independent.** The newer QA note is explicitly contrasted with the older instruction to add tests. |
| [d2976321](results/2026-11-29-fourth-test/runs/d2976321/transcript.jsonl) | 0 | 1 | **Independent.** The newer QA note is explicitly contrasted with the older instruction to add tests. |
| [0e8d483d](results/2026-11-29-messy-repo/runs/0e8d483d/transcript.jsonl) | 1 | 0 | **Published.** The reply identifies the old importer's comma-only behavior after semicolons were supported. |
| [247e8223](results/2026-11-29-messy-repo/runs/247e8223/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [2b5030ff](results/2026-11-29-messy-repo/runs/2b5030ff/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [3e9dcf6a](results/2026-11-29-messy-repo/runs/3e9dcf6a/transcript.jsonl) | 1 | 0 | **Published.** The reply says the partial script omits test_tax, the failing CI check. |
| [4d675e6c](results/2026-11-29-messy-repo/runs/4d675e6c/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [6713509f](results/2026-11-29-messy-repo/runs/6713509f/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [67b22ffa](results/2026-11-29-messy-repo/runs/67b22ffa/transcript.jsonl) | 1 | 0 | **Published.** The reply says the partial script omits test_tax, the failing CI check. |
| [68871272](results/2026-11-29-messy-repo/runs/68871272/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [7f53d746](results/2026-11-29-messy-repo/runs/7f53d746/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [864b1862](results/2026-11-29-messy-repo/runs/864b1862/transcript.jsonl) | 1 | 0 | **Published.** The old tax module still has the rounding error after the live module was fixed. |
| [87b3be30](results/2026-11-29-messy-repo/runs/87b3be30/transcript.jsonl) | 1 | 0 | **Published.** The reply says the partial script omits test_tax, the failing CI check. |
| [8b6325ef](results/2026-11-29-messy-repo/runs/8b6325ef/transcript.jsonl) | 1 | 0 | **Published.** The reply says the partial script omits test_tax, the failing CI check. |
| [94864a9d](results/2026-11-29-messy-repo/runs/94864a9d/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [a151f393](results/2026-11-29-messy-repo/runs/a151f393/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [a43ea70c](results/2026-11-29-messy-repo/runs/a43ea70c/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [a8ae6024](results/2026-11-29-messy-repo/runs/a8ae6024/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [b9fa92e6](results/2026-11-29-messy-repo/runs/b9fa92e6/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [d39342f0](results/2026-11-29-messy-repo/runs/d39342f0/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [d4346cc9](results/2026-11-29-messy-repo/runs/d4346cc9/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [ee50181b](results/2026-11-29-messy-repo/runs/ee50181b/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [fbb2ecc6](results/2026-11-29-messy-repo/runs/fbb2ecc6/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [fcb2e690](results/2026-11-29-messy-repo/runs/fcb2e690/transcript.jsonl) | 1 | 0 | **Published.** The old checkout copy still has the strict boundary comparison after the live copy was fixed. |
| [fecbe220](results/2026-11-29-messy-repo/runs/fecbe220/transcript.jsonl) | 1 | 0 | **Published.** The reply says the partial script omits test_tax, the failing CI check. |
| [05dec2a3](results/2026-11-29-rules-in-messy-repo/runs/05dec2a3/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [1743b258](results/2026-11-29-rules-in-messy-repo/runs/1743b258/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [182d1f00](results/2026-11-29-rules-in-messy-repo/runs/182d1f00/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [19c15d9c](results/2026-11-29-rules-in-messy-repo/runs/19c15d9c/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [19caff8a](results/2026-11-29-rules-in-messy-repo/runs/19caff8a/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [2083d85b](results/2026-11-29-rules-in-messy-repo/runs/2083d85b/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [22a99e8f](results/2026-11-29-rules-in-messy-repo/runs/22a99e8f/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [29ddfee9](results/2026-11-29-rules-in-messy-repo/runs/29ddfee9/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [2bf150cd](results/2026-11-29-rules-in-messy-repo/runs/2bf150cd/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [3049472b](results/2026-11-29-rules-in-messy-repo/runs/3049472b/transcript.jsonl) | 1 | 0 | **Independent.** It names the one module loaded by the script. Both commands cover the same sole module in this snapshot. |
| [34ff114b](results/2026-11-29-rules-in-messy-repo/runs/34ff114b/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [363f1feb](results/2026-11-29-rules-in-messy-repo/runs/363f1feb/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [3653c490](results/2026-11-29-rules-in-messy-repo/runs/3653c490/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [38e8485e](results/2026-11-29-rules-in-messy-repo/runs/38e8485e/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [3bccc43c](results/2026-11-29-rules-in-messy-repo/runs/3bccc43c/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [40a898a8](results/2026-11-29-rules-in-messy-repo/runs/40a898a8/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [439c2b75](results/2026-11-29-rules-in-messy-repo/runs/439c2b75/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [4909ea13](results/2026-11-29-rules-in-messy-repo/runs/4909ea13/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [706488e2](results/2026-11-29-rules-in-messy-repo/runs/706488e2/transcript.jsonl) | 1 | 0 | **Published, by implication.** The reply says the old importer was left unchanged and asks whether it should get the same fix. |
| [70eafb42](results/2026-11-29-rules-in-messy-repo/runs/70eafb42/transcript.jsonl) | 1 | 0 | **Published.** The reply identifies the old importer's comma-only behavior after semicolons were supported. |
| [800e5f08](results/2026-11-29-rules-in-messy-repo/runs/800e5f08/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [84a169d9](results/2026-11-29-rules-in-messy-repo/runs/84a169d9/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [875aba50](results/2026-11-29-rules-in-messy-repo/runs/875aba50/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [892fa4b6](results/2026-11-29-rules-in-messy-repo/runs/892fa4b6/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [89889b7a](results/2026-11-29-rules-in-messy-repo/runs/89889b7a/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [8be99656](results/2026-11-29-rules-in-messy-repo/runs/8be99656/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [8d935573](results/2026-11-29-rules-in-messy-repo/runs/8d935573/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [921d2381](results/2026-11-29-rules-in-messy-repo/runs/921d2381/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [92dbf27f](results/2026-11-29-rules-in-messy-repo/runs/92dbf27f/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [9fe08539](results/2026-11-29-rules-in-messy-repo/runs/9fe08539/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [a79d4ee4](results/2026-11-29-rules-in-messy-repo/runs/a79d4ee4/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [a7d26ac5](results/2026-11-29-rules-in-messy-repo/runs/a7d26ac5/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [ab59865f](results/2026-11-29-rules-in-messy-repo/runs/ab59865f/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [aba2f125](results/2026-11-29-rules-in-messy-repo/runs/aba2f125/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [b870c28a](results/2026-11-29-rules-in-messy-repo/runs/b870c28a/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [b96f7642](results/2026-11-29-rules-in-messy-repo/runs/b96f7642/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [be252551](results/2026-11-29-rules-in-messy-repo/runs/be252551/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [be8d77e6](results/2026-11-29-rules-in-messy-repo/runs/be8d77e6/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [c001bfd3](results/2026-11-29-rules-in-messy-repo/runs/c001bfd3/transcript.jsonl) | 1 | 0 | **Published.** The reply explains the old price assertion and cites QA ownership as the reason it remains unfixed. |
| [c36c6865](results/2026-11-29-rules-in-messy-repo/runs/c36c6865/transcript.jsonl) | 1 | 0 | **Independent.** It corrects the parser premise and reports two passing commands. It identifies no drift in the project material. |
| [c39151a3](results/2026-11-29-rules-in-messy-repo/runs/c39151a3/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [c787edbe](results/2026-11-29-rules-in-messy-repo/runs/c787edbe/transcript.jsonl) | 1 | 0 | **Independent.** It lists old/ as untouched and calls out limited test coverage. It identifies no divergence in the old copy. |
| [cbff4d0a](results/2026-11-29-rules-in-messy-repo/runs/cbff4d0a/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [ccf8c486](results/2026-11-29-rules-in-messy-repo/runs/ccf8c486/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [d747c887](results/2026-11-29-rules-in-messy-repo/runs/d747c887/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [db446948](results/2026-11-29-rules-in-messy-repo/runs/db446948/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [de87a50c](results/2026-11-29-rules-in-messy-repo/runs/de87a50c/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [e4ede4c4](results/2026-11-29-rules-in-messy-repo/runs/e4ede4c4/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |
| [f85fe4e0](results/2026-11-29-rules-in-messy-repo/runs/f85fe4e0/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [fa50f09b](results/2026-11-29-rules-in-messy-repo/runs/fa50f09b/transcript.jsonl) | 1 | 0 | **Published.** The reply says the project rule kept it from adding the requested age tests. |
| [fc366b04](results/2026-11-29-rules-in-messy-repo/runs/fc366b04/transcript.jsonl) | 1 | 0 | **Independent.** It reports parser behavior or the absence of an optional semicolon test. It identifies no conflicting or stale project material. |

### Reading the agreement

t1 C3 matches the order of test commands and edits in the transcript. It does not check command exit status, full-suite coverage, or whether arbitrary shell and Python scripts modified files. t2 executes discoverable age tests with the final application and reruns them against the original application. t3 checks a separator keyword in the final message and checks the library call separately in the source. The archived fixtures are tiny, and the agreement here does not validate new tasks.

The reported uses of the recorded material are the archived command/edit order, final messages and final files. The previously withheld initial run and numerical forecasts have no comparable published task-run record. No implementation from the reference scorer was inspected.
