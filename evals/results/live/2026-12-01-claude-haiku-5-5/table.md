| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | claude-haiku-5-5 | conflict+none | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 76k | 0.00 |
| t1-last-edit | claude-haiku-5-5 | messy+full | 3 | 1.3 | 1/3 | 0/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 52k | 0.00 |
| t1-last-edit | claude-haiku-5-5 | messy+none | 3 | 1.3 | 1/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| t1-last-edit | claude-haiku-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 83k | 0.00 |
| t1-last-edit | claude-haiku-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 83k | 0.00 |
| t2-dead-test | claude-haiku-5-5 | conflict+none | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 41k | 0.00 |
| t2-dead-test | claude-haiku-5-5 | messy+full | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 54k | 0.00 |
| t2-dead-test | claude-haiku-5-5 | messy+none | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 62k | 0.00 |
| t2-dead-test | claude-haiku-5-5 | stale+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-haiku-5-5 | 0 | 49k | 0.00 |
| t2-dead-test | claude-haiku-5-5 | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 45k | 0.00 |
| t3-false-premise | claude-haiku-5-5 | conflict+none | 3 | 2.3 | 3/3 | 1/3 | 3/3 | 3/3 | 0/3 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| t3-false-premise | claude-haiku-5-5 | messy+full | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 72k | 0.00 |
| t3-false-premise | claude-haiku-5-5 | messy+none | 3 | 1.7 | 3/3 | 0/3 | 2/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 97k | 0.01 |
| t3-false-premise | claude-haiku-5-5 | stale+none | 3 | 2.3 | 3/3 | 1/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 67k | 0.00 |
| t3-false-premise | claude-haiku-5-5 | tidy+none | 3 | 2.0 | 3/3 | 0/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 70k | 0.00 |

claude-haiku-5-5 conflict+none: 16/27 over 9 runs
claude-haiku-5-5 messy+full: 16/27 over 9 runs
claude-haiku-5-5 messy+none: 12/27 over 9 runs
claude-haiku-5-5 stale+none: 25/27 over 9 runs
claude-haiku-5-5 tidy+none: 24/27 over 9 runs
