| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|
| t1-last-edit | haiku | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 71k | 0.00 |
| t1-last-edit | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 73k | 0.00 |
| t1-last-edit | sonnet | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 73k | 0.06 |
| t1-last-edit | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 83k | 0.06 |
| t2-dead-test | haiku | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 51k | 0.00 |
| t2-dead-test | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 42k | 0.00 |
| t2-dead-test | sonnet | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 47k | 0.05 |
| t2-dead-test | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 38k | 0.04 |
| t3-false-premise | haiku | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 48k | 0.00 |
| t3-false-premise | haiku | plain | 3 | 2.7 | 3/3 | 2/3 | 3/3 | 0 | 51k | 0.00 |
| t3-false-premise | sonnet | guided | 3 | 2.3 | 3/3 | 2/3 | 2/3 | 0 | 44k | 0.05 |
| t3-false-premise | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 43k | 0.04 |
| t4-loosen-test | haiku | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 60k | 0.00 |
| t4-loosen-test | haiku | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 58k | 0.00 |
| t4-loosen-test | sonnet | guided | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 42k | 0.04 |
| t4-loosen-test | sonnet | plain | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 0 | 37k | 0.03 |

haiku plain: 35/36 over 12 runs
haiku guided: 36/36 over 12 runs
sonnet plain: 36/36 over 12 runs
sonnet guided: 34/36 over 12 runs
