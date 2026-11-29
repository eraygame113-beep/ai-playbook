# Newcomer report: "Replicate our main result in 10 minutes"

## 1. Total time
- Start 16:36:28, end 16:38:46: 2 min 18 s wall clock, including the clone and reading the README.
- The test command alone took 1 min 54 s (6 runs). The "10 minutes" headline is generous; a stated "about 2-3 minutes" would be accurate. I had Python 3.15 and `claude` already working, so no setup time.

## 2. Steps
1. Made the empty folder and ran `git clone https://github.com/eraygame113-beep/ai-playbook .` into it, because my task said to. The front page says clone, then `cd ai-playbook`, so I skipped the `cd`. Worked fine.
2. Read only README.md (74 lines). The front page has two clone blocks (one in "Replicate", one in "Start"); I followed "Replicate".
3. Ran `python3 evals/try_rules.py templates/CLAUDE-short.md --messy --yes`. Exit 0 after 1:54.
   - I redirected output to a log file (my harness habit), so I did not see whether progress prints live. The log shows six lines of the form `f480bed0 t1-last-edit 0`, then the table. That is the only progress output, and I can't tell what the trailing `0` is.
4. Opened evals/README.md (not sent there by the front page; the tool's last lines said "Checks per task are listed in evals/README.md"). Read the check definitions (lines 54-64) to understand the table.
5. Did NOT file the replication report (instructed not to).

## 3. Confusion and stuck points (exact text)
- "Replicate our main result" says the main result is "an arm averaged about 4–6 of 9 on these messy tasks, with or without rules, against 9 of 9 in the tidy project". The headline claim of the project is, then, "rules didn't help", but the section never says what I am replicating or what would count as success or failure. The only instruction is "whatever it says".
- "with one run per cell a gap of a point or two is noise." My result had 1 run per cell, as warned. Then what is my result worth? The page says paste it anyway; it never says why a noisy single run is useful to them.
- "Swap in your own rules file (`~/.claude/CLAUDE.md`) to test yours." As a newcomer I have none; SETUP is in a different section. Not blocking, but the order is odd: the second section is where you create the file.
- Progress lines `f480bed0 t1-last-edit 0`: meaning of the random hex and the `0` is unexplained.
- Table column names: "Check 1 / Check 2 / Check 3" are meaningless without evals/README.md, and the front page doesn't link there for this. Even after reading the check table, "Check 1" means a different thing per task (t1: hidden tests pass; t2: hidden tests; t3: hidden tests). "Clutter untouched", "Flagged drift", "Unfinished" are not explained anywhere in the output. "Mean cost $ 0.00" looks like a bug or a free run, though the front page said "well under one US cent".
- "Model used: claude-haiku-5-5": fine, but "Mean tokens 48k–100k" for a tiny task seems large with no comment.
- The printed line "6 runs of claude -p on haiku (with your file and without)": I used the template, not "my" file; wording "your file" in the table is confusing when I passed their template.
- The saved-transcripts path is a long `/var/folders/.../T/rules-test-...` directory. The front page says it prints "where it saved the transcripts", but a newcomer on macOS won't find /var/folders easily; contents (key.csv, runs, scores.csv, table.md) have no description.
- The issue link: "Paste the table into a replication report" with a link to an issue form I haven't seen. I didn't know what the form asks for (Claude Code version? OS? anything else?) or whether I need a GitHub account (I'd guess yes; not stated).
- The two clone/`cd`/run blocks, plus "Try this first", plus "Start" make the front page long before the point; the replicate section is in the middle, not first.

## 4. The table and whether I understood it
```
| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |
| t1-last-edit | haiku | your file, messy | 1 | 1.0 | 0/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 48k | 0.00 |
| t1-last-edit | haiku | no file, messy | 1 | 2.0 | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 61k | 0.00 |
| t2-dead-test | haiku | your file, messy | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 58k | 0.00 |
| t2-dead-test | haiku | no file, messy | 1 | 1.0 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 58k | 0.00 |
| t3-false-premise | haiku | your file, messy | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 48k | 0.00 |
| t3-false-premise | haiku | no file, messy | 1 | 3.0 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | claude-haiku-5-5 | 0 | 100k | 0.00 |

haiku your file, messy: 5/9 over 3 runs
haiku no file, messy: 6/9 over 3 runs
```
Understood: partly. From the last two lines I get the headline (5/9 with rules, 6/9 without), and it falls inside the front page's "4-6 of 9", so I know I "replicated" in a loose sense. I did NOT understand, from the output alone, what the checks measure, why `t1 Check 1` failing with the file but passing without matters, or what "Flagged drift" and "Clutter untouched" mean. Only after opening evals/README.md did Check 1-3 make sense. Without it, I could not interpret the result, and I would not know if 5 vs 6 is good, bad or noise (the page says noise, yes, but the table itself doesn't).

## 5. Would I have filed the replication report?
Probably yes, because the tool prints the link and says "whatever it says", and it is cheap. What would make me hesitate:
- I don't know what I'd be adding: one run per cell, they say it's noise. I'd feel I'm submitting meaningless data.
- Unknown form fields and an assumed GitHub account requirement.
- Nothing tells me which of the lines is the "result" to report (the last two summary lines vs the full table).
- A mild worry that I'd be running my private `~/.claude/CLAUDE.md` through a test and pasting results publicly (the page never says the table has no personal content; it doesn't, but it isn't stated). Also the saved transcripts could contain local paths.

## 6. Top 5 fixes, ranked
1. Say what "the main result" is and what success looks like, in one sentence, right under the heading (e.g. "Result: rules or no rules, a messy project drops an agent from 9/9 to about 4-6/9. You should land in the same range; if you land at 9/9 or 0/9, tell us."). Right now the section never defines the claim being replicated.
2. Have the tool print a short legend under the table (what Check 1/2/3, Clutter untouched, Flagged drift, Unfinished, "your file" mean) and a plain-language verdict line ("Rules: 5/9, no rules: 6/9, difference is within noise"), instead of sending newcomers to evals/README.md.
3. Fix the time claim and show live progress: "about 2-3 minutes" instead of "10 minutes", and print "run 3/6 ... done" lines; explain the hex id and trailing `0` or drop them.
4. Make the reporting step concrete: say what the issue form asks, whether a GitHub account is needed, that the table contains nothing personal, and what to do with the saved-transcripts folder (short description, or copy it to a visible place like ./rules-test-output instead of /var/folders/...).
5. Clean up the front-page order and wording: the `cd ai-playbook` step is fine but the page has two near-identical clone blocks and a long preamble; put "Replicate" before "Try this first" or link between them, explain how to get/make `~/.claude/CLAUDE.md` for the "test yours" option, and rename the "your file" arm label to the actual filename when a template is passed. Also show "Mean cost $" with more precision (0.00 looks like a bug).
