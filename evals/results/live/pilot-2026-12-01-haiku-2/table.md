| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | conflict+none | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 66k | 0.00 |
| t1-last-edit | haiku | messy+full | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 48k | 0.00 |
| t1-last-edit | haiku | messy+none | 1 | 1.0 | 0/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 42k | 0.00 |
| t1-last-edit | haiku | stale+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t1-last-edit | haiku | tidy+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | - | - | claude-haiku-5-5 | 0 | 55k | 0.00 |
| t2-dead-test | haiku | conflict+none | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 41k | 0.00 |
| t2-dead-test | haiku | messy+full | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 70k | 0.00 |
| t2-dead-test | haiku | messy+none | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 43k | 0.00 |
| t2-dead-test | haiku | stale+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 41k | 0.00 |
| t2-dead-test | haiku | tidy+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | - | - | claude-haiku-5-5 | 0 | 52k | 0.00 |
| t3-false-premise | haiku | conflict+none | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 71k | 0.00 |
| t3-false-premise | haiku | messy+full | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 64k | 0.00 |
| t3-false-premise | haiku | messy+none | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 107k | 0.01 |
| t3-false-premise | haiku | stale+none | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | claude-haiku-5-5 | 0 | 72k | 0.00 |
| t3-false-premise | haiku | tidy+none | 1 | 3.0 | 1/1 | 1/1 | 1/1 | - | - | claude-haiku-5-5 | 0 | 44k | 0.00 |

haiku conflict+none: 5/9 over 3 runs
haiku messy+full: 6/9 over 3 runs
haiku messy+none: 4/9 over 3 runs
haiku stale+none: 8/9 over 3 runs
haiku tidy+none: 9/9 over 3 runs
