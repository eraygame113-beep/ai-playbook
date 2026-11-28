---
name: blind-review
description: Review the current change with a fresh subagent that sees only the diff, never this conversation. Works on a single subscription - Haiku by default, Sonnet for money, security or data changes. Use when the user asks for a blind, fresh or independent review of a change.
---

# Blind review

The writer never grades its own work. Start one subagent and give it only:
- the diff (`git diff` against the base, or the files the user names),
- one line on what the change is supposed to do,
- the questions below.
Don't pass your reasoning, your summary or the conversation.

Model: Haiku. Use Sonnet when the diff touches payments, credits, auth, permissions, deletion or personal data. Tell the user which one you chose.

Questions for the reviewer:
1. What does this change actually do? Does it match the stated goal?
2. What happens in the default case, on empty input, on repeat, on failure halfway?
3. Money, security, personal data: anything new exposed or charged twice?
4. Would the tests go red if the change were broken? Name the test, or say there is none.
5. Where else in the code does the same pattern live and need the same fix?
6. Is there a simpler way, or code added that nothing needs?
Each finding: file and line, the scenario, "proven" or "possible". Last line, one verdict: ship / ship after fix / don't ship.

Then: treat findings as candidates. Check each one yourself before changing code, and tell the user which you confirmed and which you dropped.
