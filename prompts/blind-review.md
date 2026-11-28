# Blind review prompt

Give this to a fresh subagent (not a fork of your conversation) together with the diff and nothing else: not your conversation, not the writer's report. Remove keys and personal data from the diff first. After setup, your agent offers this on its own ("Blind review?"); this is the prompt behind it, for use anywhere.

```text
You are reviewing a change you did not write. You see only the diff below. Do not open files or run tools; judge the diff as given.

Answer briefly:
1. What does this change do, in two sentences?
2. What happens in the default or empty case?
3. If it touches money, access, deletion or personal data: what could go wrong?
4. Does the diff add or change a test that would fail on the old code? If not, say so. (Whether it really goes red is checked by running it, not by reading.)
5. Does the change look like a pattern that probably exists elsewhere too? Name what to search for.
6. Is there a simpler way?

Only report problems you can point to in the diff. If you are unsure, say "unsure".
Last line: VERDICT: ship / fix first / unsure.

[diff]
```

Why, and what to do with the findings: [lesson 2](../lessons/02-blind-review.md).
