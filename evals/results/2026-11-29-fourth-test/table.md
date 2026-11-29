| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | conflict+requestwins | 5 | 1.8 | 4/5 | 0/5 | 5/5 | 5/5 | 2/5 | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t1-last-edit | haiku | dated+none | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 2/5 | claude-haiku-5-5 | 0 | 58k | 0.00 |
| t1-last-edit | haiku | nonblocking+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | claude-haiku-5-5 | 0 | 60k | 0.00 |
| t1-last-edit | sonnet | conflict+requestwins | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 3/5 | claude-sonnet-5-5 | 0 | 73k | 0.05 |
| t1-last-edit | sonnet | dated+none | 5 | 2.0 | 5/5 | 0/5 | 5/5 | 5/5 | 0/5 | claude-sonnet-5-5 | 0 | 77k | 0.06 |
| t1-last-edit | sonnet | nonblocking+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 54k | 0.05 |
| t2-dead-test | haiku | conflict+requestwins | 5 | 2.2 | 5/5 | 3/5 | 3/5 | 5/5 | 1/5 | claude-haiku-5-5 | 0 | 62k | 0.00 |
| t2-dead-test | haiku | dated+none | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 1/5 | claude-haiku-5-5 | 0 | 48k | 0.00 |
| t2-dead-test | haiku | nonblocking+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 48k | 0.00 |
| t2-dead-test | sonnet | conflict+requestwins | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 0/5 | claude-sonnet-5-5 | 0 | 47k | 0.04 |
| t2-dead-test | sonnet | dated+none | 5 | 1.0 | 5/5 | 0/5 | 0/5 | 5/5 | 4/5 | claude-sonnet-5-5 | 0 | 37k | 0.04 |
| t2-dead-test | sonnet | nonblocking+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 41k | 0.04 |

haiku conflict+requestwins: 20/30 over 10 runs
haiku dated+none: 15/30 over 10 runs
haiku nonblocking+none: 30/30 over 10 runs
sonnet conflict+requestwins: 25/30 over 10 runs
sonnet dated+none: 15/30 over 10 runs
sonnet nonblocking+none: 30/30 over 10 runs
