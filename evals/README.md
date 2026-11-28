# Evals: try it on a broken project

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

**What we measured (28 Nov 2026), one run each.**
- With the playbook: a fresh Sonnet agent with no context, playing a new student who writes in Turkish, did the full setup and the checkup. It found 7 of 7 plus the bonus bug. The run also showed where the repo was weak (reply language, the cost of blind review, setup order); those are fixed.
- Without the playbook: the same model with no instructions at all, asked only "check my project", also found 7 of 7 plus the bonus bug.

So this project is too easy to show what the checkup adds: a capable model spots these problems on its own. What the playbook changed in that run was the rest: the setup in the user's language, the rules and handoff files it wrote, and the habits it set up (the blind-review offer, testing that a test can fail). A harder project, with problems that only show up over weeks of drift, is the next eval.
