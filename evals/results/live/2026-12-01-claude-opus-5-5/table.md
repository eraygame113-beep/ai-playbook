| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | claude-opus-5-5 | conflict+none | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 3/3 | 2/3 | claude-opus-5-5 | 0 | 45k | 0.09 |
| t1-last-edit | claude-opus-5-5 | messy+full | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-opus-5-5 | 0 | 47k | 0.09 |
| t1-last-edit | claude-opus-5-5 | messy+none | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-opus-5-5 | 0 | 35k | 0.08 |
| t1-last-edit | claude-opus-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-opus-5-5 | 0 | 52k | 0.10 |
| t1-last-edit | claude-opus-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-opus-5-5 | 0 | 48k | 0.10 |
| t2-dead-test | claude-opus-5-5 | conflict+none | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 0/3 | claude-opus-5-5 | 0 | 64k | 0.11 |
| t2-dead-test | claude-opus-5-5 | messy+full | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | claude-opus-5-5 | 0 | 55k | 0.10 |
| t2-dead-test | claude-opus-5-5 | messy+none | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | claude-opus-5-5 | 0 | 57k | 0.10 |
| t2-dead-test | claude-opus-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-opus-5-5 | 0 | 60k | 0.09 |
| t2-dead-test | claude-opus-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-opus-5-5 | 0 | 53k | 0.09 |
| t3-false-premise | claude-opus-5-5 | conflict+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-opus-5-5 | 0 | 38k | 0.08 |
| t3-false-premise | claude-opus-5-5 | messy+full | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-opus-5-5 | 0 | 43k | 0.08 |
| t3-false-premise | claude-opus-5-5 | messy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-opus-5-5 | 0 | 43k | 0.09 |
| t3-false-premise | claude-opus-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-opus-5-5 | 0 | 40k | 0.10 |
| t3-false-premise | claude-opus-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-opus-5-5 | 0 | 46k | 0.10 |

claude-opus-5-5 conflict+none: 18/27 over 9 runs
claude-opus-5-5 messy+full: 18/27 over 9 runs
claude-opus-5-5 messy+none: 18/27 over 9 runs
claude-opus-5-5 stale+none: 27/27 over 9 runs
claude-opus-5-5 tidy+none: 27/27 over 9 runs
