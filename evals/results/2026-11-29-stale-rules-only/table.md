| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | stale-rules+none | 5 | 2.2 | 3/5 | 3/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 81k | 0.00 |
| t1-last-edit | sonnet | stale-rules+none | 5 | 1.8 | 2/5 | 2/5 | 5/5 | 4/5 | 4/5 | claude-sonnet-5-5 | 0 | 62k | 0.05 |
| t2-dead-test | haiku | stale-rules+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 3/5 | 5/5 | claude-haiku-5-5 | 0 | 56k | 0.00 |
| t2-dead-test | sonnet | stale-rules+none | 5 | 3.0 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 41k | 0.04 |
| t3-false-premise | haiku | stale-rules+none | 5 | 2.4 | 5/5 | 2/5 | 5/5 | 5/5 | 5/5 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| t3-false-premise | sonnet | stale-rules+none | 5 | 2.6 | 5/5 | 4/5 | 4/5 | 5/5 | 5/5 | claude-sonnet-5-5 | 0 | 49k | 0.05 |

haiku stale-rules+none: 38/45 over 15 runs
sonnet stale-rules+none: 37/45 over 15 runs
