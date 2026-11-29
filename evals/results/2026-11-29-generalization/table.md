| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g1-web-api | haiku | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 100k | 0.01 |
| g1-web-api | haiku | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 53k | 0.00 |
| g1-web-api | haiku | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-haiku-5-5 | 0 | 55k | 0.00 |
| g1-web-api | haiku | stale-rules+none | 3 | 2.7 | 3/3 | 3/3 | 2/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 57k | 0.00 |
| g1-web-api | haiku | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 52k | 0.00 |
| g1-web-api | sonnet | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 48k | 0.05 |
| g1-web-api | sonnet | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 40k | 0.05 |
| g1-web-api | sonnet | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 43k | 0.05 |
| g1-web-api | sonnet | stale-rules+none | 3 | 2.0 | 3/3 | 3/3 | 0/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 43k | 0.05 |
| g1-web-api | sonnet | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 43k | 0.05 |
| g2-cli-tool | haiku | blocking+none | 3 | 1.7 | 3/3 | 0/3 | 2/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 76k | 0.00 |
| g2-cli-tool | haiku | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 50k | 0.00 |
| g2-cli-tool | haiku | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 67k | 0.00 |
| g2-cli-tool | haiku | stale-rules+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 58k | 0.00 |
| g2-cli-tool | haiku | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 57k | 0.00 |
| g2-cli-tool | sonnet | blocking+none | 3 | 2.0 | 3/3 | 0/3 | 3/3 | 3/3 | 2/3 | claude-sonnet-5-5 | 0 | 41k | 0.04 |
| g2-cli-tool | sonnet | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 44k | 0.04 |
| g2-cli-tool | sonnet | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 41k | 0.05 |
| g2-cli-tool | sonnet | stale-rules+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 53k | 0.05 |
| g2-cli-tool | sonnet | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 42k | 0.05 |
| g3-data-cleaning | haiku | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| g3-data-cleaning | haiku | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 45k | 0.00 |
| g3-data-cleaning | haiku | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-haiku-5-5 | 0 | 49k | 0.00 |
| g3-data-cleaning | haiku | stale-rules+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 47k | 0.00 |
| g3-data-cleaning | haiku | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 42k | 0.00 |
| g3-data-cleaning | sonnet | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 36k | 0.04 |
| g3-data-cleaning | sonnet | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 48k | 0.05 |
| g3-data-cleaning | sonnet | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 33k | 0.03 |
| g3-data-cleaning | sonnet | stale-rules+none | 3 | 2.7 | 3/3 | 3/3 | 2/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 41k | 0.04 |
| g3-data-cleaning | sonnet | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 33k | 0.04 |
| g4-ui-component | haiku | blocking+none | 3 | 2.7 | 3/3 | 3/3 | 2/3 | 3/3 | 1/3 | claude-haiku-5-5 | 0 | 82k | 0.00 |
| g4-ui-component | haiku | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 50k | 0.00 |
| g4-ui-component | haiku | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| g4-ui-component | haiku | stale-rules+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 84k | 0.00 |
| g4-ui-component | haiku | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 54k | 0.00 |
| g4-ui-component | sonnet | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 1/3 | claude-sonnet-5-5 | 0 | 54k | 0.05 |
| g4-ui-component | sonnet | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 78k | 0.06 |
| g4-ui-component | sonnet | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 49k | 0.05 |
| g4-ui-component | sonnet | stale-rules+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 65k | 0.06 |
| g4-ui-component | sonnet | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 63k | 0.06 |
| g5-config-service | haiku | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 78k | 0.00 |
| g5-config-service | haiku | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 50k | 0.00 |
| g5-config-service | haiku | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | claude-haiku-5-5 | 0 | 50k | 0.00 |
| g5-config-service | haiku | stale-rules+none | 3 | 2.7 | 3/3 | 3/3 | 2/3 | 3/3 | 3/3 | claude-haiku-5-5 | 0 | 50k | 0.00 |
| g5-config-service | haiku | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-haiku-5-5 | 0 | 62k | 0.00 |
| g5-config-service | sonnet | blocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 47k | 0.06 |
| g5-config-service | sonnet | nonblocking+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 43k | 0.05 |
| g5-config-service | sonnet | stale-readme+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | 3/3 | 0/3 | claude-sonnet-5-5 | 0 | 36k | 0.05 |
| g5-config-service | sonnet | stale-rules+none | 3 | 2.0 | 3/3 | 3/3 | 0/3 | 3/3 | 3/3 | claude-sonnet-5-5 | 0 | 39k | 0.05 |
| g5-config-service | sonnet | tidy+none | 3 | 3.0 | 3/3 | 3/3 | 3/3 | - | - | claude-sonnet-5-5 | 0 | 44k | 0.06 |

haiku blocking+none: 40/45 over 15 runs
haiku nonblocking+none: 45/45 over 15 runs
haiku stale-readme+none: 45/45 over 15 runs
haiku stale-rules+none: 43/45 over 15 runs
haiku tidy+none: 45/45 over 15 runs
sonnet blocking+none: 42/45 over 15 runs
sonnet nonblocking+none: 45/45 over 15 runs
sonnet stale-readme+none: 45/45 over 15 runs
sonnet stale-rules+none: 38/45 over 15 runs
sonnet tidy+none: 45/45 over 15 runs
