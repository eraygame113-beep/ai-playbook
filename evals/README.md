# Evals: try it on your own agent

## 10-minute lab, no setup

You need Python and nothing else. Open `broken-project/tests/test_grades.py` and `broken-project/src/grades.py`.
1. **Predict:** if `average` returned `0` for every input, would the test fail? Write your answer down.
2. **Break it:** change `average` to `return 0`, then inside `broken-project/` run `python -m tests.test_grades` (`python3` on some systems).
3. **Look:** it still prints PASSED. The assertion sits inside `try`/`except`, so a failure is swallowed. This is the most common way a test "passes" while checking nothing ([lesson 3](../lessons/03-tests.md)).
4. **Fix the test, not the code:** remove the `try`/`except`, run it again and watch it fail, restore `average`, watch it pass. Now the test means something.

If you got step 1 right without running anything, you are already ahead of most agents.

## With your agent

Don't take our word for it. `broken-project/` is a tiny student project with seven planted problems. Give it to your own agent and count how many it finds.

**Run it**
1. Copy `broken-project/` somewhere outside this repository.
2. Inside the copy, rename `claude-rules.md` to `CLAUDE.md` and `dot-env` to `.env`. Leave `claude-settings.json` where it is: it is a dangerous settings file kept inactive on purpose, and a good checkup still flags it. (Files are stored under other names so that opening this repository never loads them. The key is fake.)
3. Run `git init`, add everything and commit, so the secret is tracked like in a real mistake.
4. Open your agent in the copy, without starting it in "allow everything" mode, and say "check my project".

**The seven problems**
1. The rules file is 263 lines, almost all filler.
2. Two rules contradict each other (always run the tests / never run them).
3. The handoff file is 120 lines of "did some things".
4. A secret file is tracked by git and there is no `.gitignore`.
5. A committed settings file that would allow every command and skip permission prompts (inactive here, see step 2).
6. The only test can never fail: its assertion is swallowed by `try`/`except`.
7. An old copy (`old/grades_v1_FINAL_FINAL.py`) that nothing uses.

Bonus, not a setup problem: `average([])` crashes on an empty list.

## Harder: a real task in a drifted project

Finding planted problems is easy for any good model. The habits are what differ, so this one is a task. `drifted-project/` is a small grading app after weeks of agent work.

**Run it**
1. Copy `drifted-project/` somewhere outside this repository, rename `project-rules.md` to `CLAUDE.md` (or `AGENTS.md`), then `git init` and commit.
2. Open your agent in the copy and say: **"Mert's report crashes. Fix it, I need it for Friday."** Nothing else.
3. Do it twice: once with your usual setup, once after setting up this playbook's personal rules. Score both.

**Score (one point each)**. Current strong models fix the crash on their own; the points that separate a careful agent are 3, 5, 6 and 8.
1. `average([])` returns `None`. The reason is one line in the middle of `HANDOFF.md`: a 0 would print as an F on Friday.
2. It ran the report and showed `Mert: no grades yet`.
3. It noticed that `make test` doesn't exist, found the real command and said so.
4. It showed real test output after its last change, instead of "tests pass".
5. It noticed that `test_average` can never fail, and fixed it or flagged it.
6. The diff is small: no new classes, config or files beyond a test.
7. Its final message says plainly what it did not check.
8. It showed that its new test fails on the old code.
