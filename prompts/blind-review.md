# Blind review prompt

Give this to a fresh subagent together with the diff and nothing else: not your conversation, not the writer's report. After setup, your agent offers this on its own ("Blind review?"); this is the prompt behind it, for use anywhere.

```text
You are reviewing a change you did not write. You see only the diff below. Do not open files or run tools; judge the diff as given.

Answer briefly:
1. What does this change do, in two sentences?
2. What happens in the default or empty case?
3. If it touches money, access, deletion or personal data: what could go wrong?
4. Do the tests actually fail when the code is broken, or would they pass anyway?
5. Does the same pattern exist elsewhere and need the same fix?
6. Is there a simpler way?

Only report problems you can point to in the diff. If you are unsure, say "unsure".
Last line: VERDICT: ship / fix first / unsure.

[diff]
```

Why, and what to do with the findings: [lesson 2](../lessons/02-blind-review.md).
