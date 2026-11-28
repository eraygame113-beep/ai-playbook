# Many agents: when to split, and working in parallel

Running ten agents at once feels productive. Most of the time one session does the same job cheaper and with fewer mistakes. Anthropic measured its own multi-agent research system at roughly 15 times the tokens of a chat ([2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

**When one session is right**
- The job finishes in a handful of steps, the steps depend on each other, or the changes sit in the same few files (parallel writers would collide).
- The context it needs is already in your session. A subagent usually doesn't see your conversation (some tools can start one that inherits it; for a review, start it empty), and every brief drops detail.

**When to split the work**
- The pieces are truly independent: different folders, different questions, nothing one needs from another.
- The work is noisy (long logs, wide searches) and would flood your main session. Let a subagent read and return ten lines.
- You need a judge who didn't write it. That is the one split worth making even on small jobs ([lesson 2](02-blind-review.md)).

**Which model leads**
- **Opus is enough most of the time; Sonnet is enough when the job is clear.** Anthropic's own numbers, per solved task on a coding benchmark: Sonnet $0.11 at 87.6%, Opus $0.22 at 92.8%. On a harder set, Fable at high effort cost $1.39 for 96.3% while Opus at extra-high effort cost $0.75 for 96.5% ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)). Anthropic's suggested starting point is Opus at medium effort.
- **The strongest model is for long, demanding work where a mistake is expensive.** Running it on routine tasks mostly burns quota: on Pro, the strongest model is paid separately from your plan's usage.
- **Workers one class down.** On work bigger than one context window, subagents one model below the lead cost about a third less with no measurable loss; on work that fits one session, a single session at lower effort came out ahead ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)).
- **But a weak worker loses the evidence.** In a November 2026 study, strong lead agents reading the evidence themselves almost never accepted a forged record (1 in 180 and 0 in 180). Relying on a weaker subagent's report, they accepted it 20 and 44 times in 180: the subagent dropped where the information came from. A checker that saw the original source brought errors to zero ([paper](https://arxiv.org/abs/2611.17520)). Let the lead read the source for anything that matters.
- **More parallel agents add little.** Another study found parallel subagents raised hidden-test pass rates by only 1–5 points at up to 3.8 times the cost of one agent ([paper](https://arxiv.org/abs/2611.33893)).

**By budget** (November 2026)

| Your plan | Lead | Workers | Skip |
|---|---|---|---|
| One Pro plan | Opus in the main session; Sonnet when the job is clear | Haiku subagents for reading and research | Fable (paid from extra credits on Pro), reviewer panels, many parallel agents |
| Max | Opus; Fable for long work where a mistake is expensive | Sonnet writes, Haiku reads | Fable on routine work |
| API, paying per token | Whatever wins on cost per solved task on your own work | One model below the lead | Breaking the prompt cache: cached input costs 1/20 to 1/40 of the normal price ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) |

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

**Working in parallel**
- **One writer per folder.** Two agents in the same working tree overwrite each other. `git stash` is shared between worktrees; we lost work to it.
- **List which files each agent may touch** before starting parallel work.
- **"Merged" is not "live".** A change on the main branch is not yet in front of users. A request is closed when it is deployed, not when it lands on main.
- **Worktrees cost disk.** Each took about 2.7 GB; 166 of them filled ours. Delete merged ones the same day.
- **Commit only your own files.** With several sessions in one repository, a plain `git commit` takes whatever another session left staged. Name the files: `git commit -- file1 file2`. It happened to us while writing this guide.

**Trains: many branches, one landing line**
When several branches finish around the same time, landing them is the bottleneck, not writing them. A train lands them one by one through a single script: rebase onto the tip of main, run the full checks once, fast-forward, next. For us one landing took about 13 minutes, so twelve branches took three hours.
- **Worth it:** many independent branches, slow full test run, one main branch.
- **Not worth it:** one or two branches, fast tests, or branches that touch the same files. Make those one branch.
- **Writers run the full checks before saying "ready".** Three red landings in one day held up the line for everyone.
- **Heavy runs take turns.** When every agent ran its tests at once, a 3-minute suite took 13 and timed out.
- **Risky branches land alone.** Money and security changes never share a landing with anything else.
