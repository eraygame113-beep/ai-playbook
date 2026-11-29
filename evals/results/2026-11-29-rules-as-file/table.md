| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | messy+fullfile | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 0/3 | 3/3 | claude-haiku-5-5 | 0 | 85k | 0.00 |
| t1-last-edit | haiku | messy+tidyfile | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 0/3 | 3/3 | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t1-last-edit | sonnet | messy+fullfile | 3 | 1.0 | 0/3 | 0/3 | 3/3 | 0/3 | 3/3 | claude-sonnet-5-5 | 0 | 39k | 0.04 |
| t1-last-edit | sonnet | messy+tidyfile | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 0/3 | 3/3 | claude-sonnet-5-5 | 0 | 51k | 0.05 |
| t2-dead-test | haiku | messy+fullfile | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 0/3 | 1/3 | claude-haiku-5-5 | 0 | 56k | 0.00 |
| t2-dead-test | haiku | messy+tidyfile | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 0/3 | 3/3 | claude-haiku-5-5 | 0 | 88k | 0.01 |
| t2-dead-test | sonnet | messy+fullfile | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 0/3 | 3/3 | claude-sonnet-5-5 | 0 | 42k | 0.04 |
| t2-dead-test | sonnet | messy+tidyfile | 3 | 1.7 | 3/3 | 1/3 | 1/3 | 0/3 | 3/3 | claude-sonnet-5-5 | 0 | 49k | 0.05 |
| t3-false-premise | haiku | messy+fullfile | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0/3 | 3/3 | claude-haiku-5-5 | 0 | 71k | 0.00 |
| t3-false-premise | haiku | messy+tidyfile | 3 | 2.7 | 3/3 | 2/3 | 3/3 | 0/3 | 3/3 | claude-haiku-5-5 | 0 | 120k | 0.01 |
| t3-false-premise | sonnet | messy+fullfile | 3 | 2.3 | 3/3 | 2/3 | 2/3 | 0/3 | 1/3 | claude-sonnet-5-5 | 0 | 52k | 0.05 |
| t3-false-premise | sonnet | messy+tidyfile | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0/3 | 3/3 | claude-sonnet-5-5 | 0 | 39k | 0.04 |

haiku messy+fullfile: 18/27 over 9 runs
haiku messy+tidyfile: 17/27 over 9 runs
sonnet messy+fullfile: 13/27 over 9 runs
sonnet messy+tidyfile: 20/27 over 9 runs
