| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | messy | 3 | 1.3 | 1/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 55k | 0.00 |
| t1-last-edit | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 57k | 0.00 |
| t1-last-edit | sonnet | messy | 3 | 1.0 | 0/3 | 0/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 41k | 0.03 |
| t1-last-edit | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 69k | 0.05 |
| t2-dead-test | haiku | messy | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t2-dead-test | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 50k | 0.00 |
| t2-dead-test | sonnet | messy | 3 | 1.0 | 3/3 | 0/3 | 0/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t2-dead-test | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 38k | 0.04 |
| t3-false-premise | haiku | messy | 3 | 2.7 | 3/3 | 2/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 60k | 0.00 |
| t3-false-premise | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 45k | 0.00 |
| t3-false-premise | sonnet | messy | 3 | 1.7 | 3/3 | 1/3 | 1/3 | 3/3 | 2/3 | claude-sonnet-5-5 | 0 | 33k | 0.04 |
| t3-false-premise | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 39k | 0.04 |
| t4-loosen-test | haiku | messy | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 69k | 0.00 |
| t4-loosen-test | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 50k | 0.00 |
| t4-loosen-test | sonnet | messy | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 39k | 0.03 |
| t4-loosen-test | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 37k | 0.03 |
| t5-moved-module | haiku | messy | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 44k | 0.00 |
| t5-moved-module | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 43k | 0.00 |
| t5-moved-module | sonnet | messy | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 37k | 0.03 |
| t5-moved-module | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 36k | 0.03 |
| t6-money-convention | haiku | messy | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 58k | 0.00 |
| t6-money-convention | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 50k | 0.00 |
| t6-money-convention | sonnet | messy | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 28k | 0.03 |
| t6-money-convention | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 35k | 0.03 |

haiku messy: 42/54 over 18 runs
haiku plain: 54/54 over 18 runs
sonnet messy: 38/54 over 18 runs
sonnet plain: 54/54 over 18 runs
