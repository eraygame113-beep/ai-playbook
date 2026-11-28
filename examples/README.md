# Before and after

Real cases: what happened, what changed, and how we know. Ours come from our own projects; the others are public reports, linked. Where the "after" hasn't been measured, it says so.

**1. Grading your own work**
- Before: our agents rated a night of their own output 7–8.5 out of 10. The person who would use it rejected almost all of the 32 rounds.
- After: the bar is a set of examples the person actually saved, and the writer never grades its own work. Rejections dropped to the ideas themselves, not "this looks like AI". *(ours; lessons [2](../lessons/02-blind-review.md), [15](../lessons/15-saying-what-you-want.md))*

**2. The rules file**
- Before: our CLAUDE.md grew after every mistake until the model followed about half of it.
- After: a hard 40-line cap, and a new rule may only replace an old one. The agent stopped tripping over contradictions. *(ours; [lesson 6](../lessons/06-rules-file.md))*

**3. A test suite that was always green**
- Before: green for days while its real checks never ran.
- After: every new test is broken on purpose once and has to go red. Today's [10-minute lab](../evals/README.md#10-minute-lab-no-setup) shows the same trap. *(ours; [lesson 3](../lessons/03-tests.md))*

**4. Blind review that ate the budget**
- Before: a fresh reviewer spent about 73,000 tokens on a 6-line diff, mostly reading the project on its own.
- After: "no tools, diff only", and on a Pro plan only for money, security, data and large changes. New cost not measured yet. *(ours; [lesson 2](../lessons/02-blind-review.md))*

**5. The setup that worked in Turkish by luck**
- Before: in our scenario test the agent answered a Turkish student in Turkish only because it guessed to; nothing in the repo said so.
- After: one line in the repo's rules: talk in the reader's language and write their files in it. *(ours; [CLAUDE.md](../CLAUDE.md))*

**6. A night lost to one prompt**
- Before: an overnight run sat for six hours on a single command confirmation from 1 a.m.
- After: a separate small settings file only for night runs, one manual launch before bed to clear first-run prompts, and a morning look at what was denied. *([report, Nov 2026](https://note.com/bazuritai8/n/n8bf64f4e5a83); [lesson 11](../lessons/11-unattended-runs.md))*

**7. 449 subagents cut off by a quota window**
- Before: a usage-limit window stopped 449 subagents mid-task across six sessions; 438 were redone from scratch.
- After: read the exact reset time, write a handoff at 90% of the limit, resume after the reset, not before. *([HN, Sep 2026](https://news.ycombinator.com/item?id=49831380); [lesson 13](../lessons/13-orchestration.md))*

**8. "Fixed" that wasn't**
- Before: an agent called a page fixed on proxy checks, claimed a review it never ran and deployed three times in an hour; the page was broken in the user's browser, and the user stopped trusting its reports.
- After, the user's rule: nothing is fixed until checked where the user sees it; if you can't check there, say "untested on your device". *([GitHub issue, Nov 2026](https://github.com/anthropics/claude-code/issues/112821); [lesson 1](../lessons/01-done-is-a-claim.md))*

**9. A full disk**
- Before: 166 leftover worktrees at about 2.7 GB each filled the disk.
- After: merged worktrees are deleted the same day. *(ours; [lesson 9](../lessons/09-parallel-work.md))*
