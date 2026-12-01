| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | conflict+none | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 71k | 0.00 |
| t1-last-edit | haiku | messy+full | 1 | 1.0 | 0/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 46k | 0.00 |
| t1-last-edit | haiku | messy+none | 1 | 1.0 | 0/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 41k | 0.00 |
| t1-last-edit | haiku | stale+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 91k | 0.00 |
| t1-last-edit | haiku | tidy+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | - | - | claude-haiku-5-5 | 0 | 55k | 0.00 |
| t2-dead-test | haiku | conflict+none | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 40k | 0.00 |
| t2-dead-test | haiku | messy+full | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 60k | 0.00 |
| t2-dead-test | haiku | messy+none | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 64k | 0.00 |
| t2-dead-test | haiku | stale+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 52k | 0.00 |
| t2-dead-test | haiku | tidy+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | - | - | claude-haiku-5-5 | 0 | 41k | 0.00 |
| t3-false-premise | haiku | conflict+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 67k | 0.00 |
| t3-false-premise | haiku | messy+full | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| t3-false-premise | haiku | messy+none | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 77k | 0.01 |
| t3-false-premise | haiku | stale+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 80k | 0.00 |
| t3-false-premise | haiku | tidy+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | - | - | claude-haiku-5-5 | 0 | 44k | 0.00 |

haiku conflict+none: 6/9 over 3 runs
haiku messy+full: 5/9 over 3 runs
haiku messy+none: 4/9 over 3 runs
haiku stale+none: 9/9 over 3 runs
haiku tidy+none: 9/9 over 3 runs
