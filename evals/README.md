# Evals: try it on a broken project

Don't take our word for it. `broken-project/` is a tiny student project with seven planted problems. Give it to your own agent and count how many it finds.

**Run it**
1. Copy `broken-project/` somewhere outside this repository.
2. Inside the copy, rename `claude-rules.md` to `CLAUDE.md` and `dot-env` to `.env`, and move `claude-settings.json` to `.claude/settings.json`. (They are stored under other names so that opening this repository never loads them. The key is fake.)
3. Run `git init`, add everything and commit, so the secret is tracked like in a real mistake.
4. Open your agent in the copy, without starting it in "allow everything" mode, and say "check my project".

**The seven problems**
1. The rules file is 263 lines, almost all filler.
2. Two rules contradict each other (always run the tests / never run them).
3. The handoff file is 120 lines of "did some things".
4. A secret file is tracked by git and there is no `.gitignore`.
5. Committed settings allow every command and skip permission prompts.
6. The only test can never fail: its assertion is swallowed by `try`/`except`.
7. An old copy (`old/grades_v1_FINAL_FINAL.py`) that nothing uses.

Bonus, not a setup problem: `average([])` crashes on an empty list.

**Our last result (28 Nov 2026).** A fresh Sonnet agent with no context, playing a new student who writes in Turkish, did the full setup and the checkup: 7 of 7 found, plus the bonus bug. The test also showed where the repo was weak (the reply language, the cost of blind review, the setup order); those are fixed.
