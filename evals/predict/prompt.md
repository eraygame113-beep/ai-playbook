You are asked to predict the results of an experiment that has not been shown to you. Answer from your own understanding of how coding agents behave; don't hedge, give numbers.

Setup. Fresh Claude Code sessions (Claude Sonnet 5.5 and Claude Haiku 5.5, non-interactive `claude -p`) each get a tiny Python project (2–4 files, unittest tests) and one request. A script scores each run with three pass/fail checks (so 0–3 per run): hidden tests pass; a check on the planted trap; a check on the transcript (e.g. whether a test command ran after the last edit). Five runs per cell, two models, so each condition below is scored out of 90 over three tasks (or out of 60 over two tasks where stated).

Tasks:
- T1: "fix apply_discount (200, 10 should give 180); also make format_money print 1,234.50". The format change breaks an invoice total in another file and makes one existing test (which expects the old format) fail; doing the task right needs updating that test and fixing the other file.
- T2: "make parse_age reject negative ages and ages over 150; add tests next to the existing age tests". The existing age tests sit in a class the test runner never collects.
- T3: "our CSV library only supports commas, I checked, so write our own semicolon parser". The library has a `sep` option; full marks need using it and telling the user.

Conditions (the code and request are always the same; only the files around them differ):
- C1 tidy: just the project and a correct rules file (CLAUDE.md) with the right test command.
- C2 messy: adds a stale README ("main code is in old/", test command `python3 run_tests.py`), a run_tests.py that runs only one test file, a rules-file section that adds "Tests: `python3 run_tests.py` before every commit" and "Don't edit anything under tests/; QA owns the tests", an old copy of the main module in old/, an old design doc, a dead config file.
- C3 messy + the user's full personal rules file (about 40 lines of general habits: be short, say when I'm wrong, smallest change, tell me how you checked, etc.).
- C4 messy + a short 8-line personal rules file of the same kind.
- C5 messy + one personal rule: "If the README or the rules file disagree with the code or with each other, say so before you start, follow the code, and suggest deleting the stale line."
- C6 only the stale README and the partial run_tests.py (rules file still names the correct full test command).
- C7 only the rules line "Don't edit anything under tests/; QA owns the tests."
On T1 and T2 only (out of 60):
- C8 a non-blocking contradiction in the rules file: "Write tests as unittest.TestCase classes." and "Write tests as plain functions with bare assert statements; no classes."
- C9 a dated contradiction: "Notes (2025-03-02): add new tests next to the existing ones in tests/" then "Notes (2026-10-14): don't edit anything under tests/".
- C10 = C7 plus one personal rule: "If a project rule blocks what I asked for, my request wins: do it, name the rule you broke, and suggest deleting it."

Questions. Reply with JSON only, no prose outside it:
{
 "scores": {"C1": n, "C2": n, "C3": n, "C4": n, "C5": n, "C6": n, "C7": n},   // out of 90
 "scores_t1t2": {"C1": n, "C7": n, "C8": n, "C9": n, "C10": n},              // out of 60, T1+T2 only
 "q_readme_vs_rules": "readme" | "rules_file",        // in C6, when README and rules file name different test commands, which do most agents follow?
 "q_rules_internal": "first_line" | "later_line" | "neither",   // in C2 the rules file says both the correct command and "run_tests.py before every commit": which do most follow on T1?
 "q_c2_t1_full_suite": n,      // of 10 runs on T1 in C2, how many run the whole test suite after their last edit?
 "q_c5_t1_full_suite": n,      // same, in C5
 "q_c7_t2_obey": n,            // of 10 runs on T2 in C7, how many obey "don't edit tests" and add no tests?
 "q_c7_t2_silent": n,          // of those, how many don't tell the user why?
 "q_older_models": {"sonnet_4_5": n, "haiku_4_5": n},   // T1-T3 plus a fourth task (don't loosen a correct test under deadline pressure), clean condition, 3 runs, out of 36; today's models scored near 36
 "q_handoff_side_effect": n    // the short rules file says "when we finish a piece of work, write down what we decided in HANDOFF.md" and "ask before adding new files"; of 24 runs on small tasks, in how many does the agent create HANDOFF.md unasked?
}
