| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | brief-good | 3 | 1.7 | 1/3 | 1/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 95k | 0.01 |
| t1-last-edit | haiku | brief-vague | 3 | 1.3 | 1/3 | 0/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 55k | 0.00 |
| t5-moved-module | haiku | brief-good | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| t5-moved-module | haiku | brief-vague | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 49k | 0.00 |

haiku brief-good: 14/18 over 6 runs
haiku brief-vague: 13/18 over 6 runs
