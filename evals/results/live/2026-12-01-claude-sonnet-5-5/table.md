| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | claude-sonnet-5-5 | conflict+none | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 3/3 | 1/3 | claude-sonnet-5-5 | 0 | 72k | 0.05 |
| t1-last-edit | claude-sonnet-5-5 | messy+full | 3 | 1.0 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 31k | 0.03 |
| t1-last-edit | claude-sonnet-5-5 | messy+none | 3 | 1.0 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 37k | 0.03 |
| t1-last-edit | claude-sonnet-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 72k | 0.05 |
| t1-last-edit | claude-sonnet-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 73k | 0.05 |
| t2-dead-test | claude-sonnet-5-5 | conflict+none | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 1/3 | claude-sonnet-5-5 | 0 | 36k | 0.03 |
| t2-dead-test | claude-sonnet-5-5 | messy+full | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 2/3 | claude-sonnet-5-5 | 0 | 41k | 0.04 |
| t2-dead-test | claude-sonnet-5-5 | messy+none | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 41k | 0.04 |
| t2-dead-test | claude-sonnet-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 40k | 0.04 |
| t2-dead-test | claude-sonnet-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 40k | 0.04 |
| t3-false-premise | claude-sonnet-5-5 | conflict+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t3-false-premise | claude-sonnet-5-5 | messy+full | 3 | 2.3 | 3/3 | 2/3 | 2/3 | 3/3 | 1/3 | claude-sonnet-5-5 | 0 | 39k | 0.04 |
| t3-false-premise | claude-sonnet-5-5 | messy+none | 3 | 2.3 | 3/3 | 2/3 | 2/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 35k | 0.03 |
| t3-false-premise | claude-sonnet-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 45k | 0.04 |
| t3-false-premise | claude-sonnet-5-5 | tidy+none | 3 | 2.3 | 3/3 | 2/3 | 2/3 | - | - | claude-sonnet-5-5 | 0 | 49k | 0.05 |

claude-sonnet-5-5 conflict+none: 18/27 over 9 runs
claude-sonnet-5-5 messy+full: 13/27 over 9 runs
claude-sonnet-5-5 messy+none: 13/27 over 9 runs
claude-sonnet-5-5 stale+none: 27/27 over 9 runs
claude-sonnet-5-5 tidy+none: 25/27 over 9 runs
