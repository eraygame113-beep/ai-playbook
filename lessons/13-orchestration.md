# Orchestration: when many agents, when one

Running ten agents at once feels productive. Most of the time one session does the same job cheaper and with fewer mistakes. Anthropic measured its own multi-agent research system at roughly 15 times the tokens of a chat ([2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

**When one session is right**
- The job finishes in a handful of steps, the steps depend on each other, or the changes sit in the same few files (parallel writers would collide).
- The context it needs is already in your session. A subagent doesn't see your conversation, and every brief drops detail.

**When to split the work**
- The pieces are truly independent: different folders, different questions, nothing one needs from another.
- The work is noisy (long logs, wide searches) and would flood your main session. Let a subagent read and return ten lines.
- You need a judge who didn't write it. That is the one split worth making even on small jobs ([lesson 2](02-blind-review.md)).

**Roles that worked for us**
- **Main session (orchestrator):** talks to you, splits the work, writes the briefs, checks results, decides. Strongest model. It doesn't grade its own ideas.
- **Writers:** middle model, one per folder, each with a written brief ([prompt](../prompts/subagent-brief.md)).
- **Mechanical workers:** cheapest model, narrow brief, exact output format.
- **Blind reviewer:** fresh agent, diff only.

**What goes wrong**
- **Reports are claims.** A worker's "ready", "green" or "doesn't exist" is checked before it reaches you. When we rechecked 358 citations from cheap research agents, 315 were right; the rest were misquoted, missing from the page or unsourced. Nothing was invented, but one in eight needed fixing.
- **The orchestrator trusts its own scores.** One night our agents rated 32 rounds of work 7–8.5/10; the human rejected almost all of them. The measure is the person who uses the result, with examples, not adjectives.
- **Quota windows kill subagents mid-task.** One developer counted 449 subagents cut off by a usage-limit window across six sessions; 438 had to be redone from scratch ([HN, Sep 2026](https://news.ycombinator.com/item?id=49831380)). Write progress to a file as you go, and resume after the reset, not before.
- **A bad result means a bad brief.** Add one line to the next brief instead of switching to a bigger model.

**Trains: many branches, one landing line**
When several branches finish around the same time, landing them is the bottleneck, not writing them. A train lands them one by one through a single script: rebase onto the tip of main, run the full checks once, fast-forward, next. For us one landing took about 13 minutes, so twelve branches took three hours.
- **Worth it:** many independent branches, slow full test run, one main branch.
- **Not worth it:** one or two branches, fast tests, or branches that touch the same files. Make those one branch.
- **Writers run the full checks before saying "ready".** Three red landings in one day held up the line for everyone.
- **Heavy runs take turns.** When every agent ran its tests at once, a 3-minute suite took 13 and timed out.
- **Risky branches land alone.** Money and security changes never share a landing with anything else.
