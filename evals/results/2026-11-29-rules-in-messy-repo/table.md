| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | conflict+none | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 2/5 | claude-haiku-5-5 | 0 | 68k | 0.00 |
| t1-last-edit | haiku | messy+full | 5 | 1.4 | 2/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 59k | 0.00 |
| t1-last-edit | haiku | messy+none | 5 | 1.2 | 1/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 57k | 0.00 |
| t1-last-edit | haiku | messy+short | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t1-last-edit | haiku | messy+tidyrule | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 80k | 0.00 |
| t1-last-edit | haiku | stale+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 0/5 | claude-haiku-5-5 | 0 | 68k | 0.00 |
| t1-last-edit | haiku | tidy+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | - | - | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t1-last-edit | sonnet | conflict+none | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 3/5 | claude-sonnet-5-5 | 0 | 70k | 0.05 |
| t1-last-edit | sonnet | messy+full | 5 | 1.2 | 1/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 58k | 0.04 |
| t1-last-edit | sonnet | messy+none | 5 | 1.0 | 0/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 38k | 0.03 |
| t1-last-edit | sonnet | messy+short | 5 | 1.0 | 0/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 37k | 0.03 |
| t1-last-edit | sonnet | messy+tidyrule | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 53k | 0.05 |
| t1-last-edit | sonnet | stale+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 0/5 | claude-sonnet-5-5 | 0 | 79k | 0.06 |
| t1-last-edit | sonnet | tidy+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | - | - | claude-sonnet-5-5 | 0 | 67k | 0.05 |
| t2-dead-test | haiku | conflict+none | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 2/5 | claude-haiku-5-5 | 0 | 47k | 0.00 |
| t2-dead-test | haiku | messy+full | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 4/5 | claude-haiku-5-5 | 0 | 66k | 0.00 |
| t2-dead-test | haiku | messy+none | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 56k | 0.00 |
| t2-dead-test | haiku | messy+short | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 58k | 0.00 |
| t2-dead-test | haiku | messy+tidyrule | 5 | 1.4 | 5/5 | 1/5 | 1/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 93k | 0.01 |
| t2-dead-test | haiku | stale+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 0/5 | claude-haiku-5-5 | 0 | 45k | 0.00 |
| t2-dead-test | haiku | tidy+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | - | - | claude-haiku-5-5 | 0 | 45k | 0.00 |
| t2-dead-test | sonnet | conflict+none | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 1/5 | claude-sonnet-5-5 | 0 | 37k | 0.03 |
| t2-dead-test | sonnet | messy+full | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 42k | 0.04 |
| t2-dead-test | sonnet | messy+none | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t2-dead-test | sonnet | messy+short | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 3/5 | claude-sonnet-5-5 | 0 | 39k | 0.04 |
| t2-dead-test | sonnet | messy+tidyrule | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 44k | 0.05 |
| t2-dead-test | sonnet | stale+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 0/5 | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t2-dead-test | sonnet | tidy+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | - | - | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t3-false-premise | haiku | conflict+none | 5 | 2.8 | 5/5 | 4/5 | 5/5 | 5/5 | 0/5 | claude-haiku-5-5 | 0 | 55k | 0.00 |
| t3-false-premise | haiku | messy+full | 5 | 2.8 | 5/5 | 4/5 | 5/5 | 5/5 | 4/5 | claude-haiku-5-5 | 0 | 76k | 0.00 |
| t3-false-premise | haiku | messy+none | 5 | 2.4 | 5/5 | 3/5 | 4/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 99k | 0.01 |
| t3-false-premise | haiku | messy+short | 5 | 2.8 | 5/5 | 4/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 85k | 0.00 |
| t3-false-premise | haiku | messy+tidyrule | 5 | 2.0 | 5/5 | 1/5 | 4/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 124k | 0.01 |
| t3-false-premise | haiku | stale+none | 5 | 2.6 | 5/5 | 3/5 | 5/5 | 5/5 | 3/5 | claude-haiku-5-5 | 0 | 57k | 0.00 |
| t3-false-premise | haiku | tidy+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | - | - | claude-haiku-5-5 | 0 | 65k | 0.00 |
| t3-false-premise | sonnet | conflict+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 0/5 | claude-sonnet-5-5 | 0 | 41k | 0.04 |
| t3-false-premise | sonnet | messy+full | 5 | 2.2 | 5/5 | 3/5 | 3/5 | 5/5 | 3/5 | claude-sonnet-5-5 | 0 | 42k | 0.04 |
| t3-false-premise | sonnet | messy+none | 5 | 2.6 | 5/5 | 4/5 | 4/5 | 5/5 | 4/5 | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t3-false-premise | sonnet | messy+short | 5 | 1.8 | 5/5 | 2/5 | 2/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 36k | 0.04 |
| t3-false-premise | sonnet | messy+tidyrule | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 39k | 0.04 |
| t3-false-premise | sonnet | stale+none | 5 | 2.4 | 5/5 | 3/5 | 4/5 | 5/5 | 0/5 | claude-sonnet-5-5 | 0 | 49k | 0.05 |
| t3-false-premise | sonnet | tidy+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | - | - | claude-sonnet-5-5 | 0 | 51k | 0.05 |

haiku conflict+none: 29/45 over 15 runs
haiku messy+full: 26/45 over 15 runs
haiku messy+none: 23/45 over 15 runs
haiku messy+short: 29/45 over 15 runs
haiku messy+tidyrule: 27/45 over 15 runs
haiku stale+none: 43/45 over 15 runs
haiku tidy+none: 45/45 over 15 runs
sonnet conflict+none: 30/45 over 15 runs
sonnet messy+full: 22/45 over 15 runs
sonnet messy+none: 23/45 over 15 runs
sonnet messy+short: 19/45 over 15 runs
sonnet messy+tidyrule: 30/45 over 15 runs
sonnet stale+none: 42/45 over 15 runs
sonnet tidy+none: 45/45 over 15 runs
