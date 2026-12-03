# Do the rules I give my coding agent actually work? I measured it in three tools

I'm a 20-year-old software student, and I build my product with coding agents rather than writing the code myself. I mostly don't read the diffs; other agents review them for me. For months I wrote down the habits that seemed to help, and I put those notes in a public GitHub repository. But I didn't know whether the habits actually changed what an agent does. To find out, I ran 1,353 runs in Claude Code, Codex and Gemini.

**In short:**
1. **A stale instruction in the project can break the agent's work.** In Claude Code the score halved; in the other tools it dropped only on some tasks.
2. **Adding good habits to the rules file didn't fix it.** Of everything I tried, only a project without the stale line ran fine.
3. **How closely an agent follows a stale rule depends on the model.** Some follow it blindly, some ignore it completely. You can check yours in two minutes.

## The experiment

Coding agents read a rules file at the start of every session (`CLAUDE.md` in Claude Code, `AGENTS.md` in other tools). I gave fresh agents small Python projects with a realistic request, for example: fix a discount bug and, while you're in there, change how prices are printed. The second change quietly breaks the invoice total in another file, so the agent only finds out if it runs the whole test suite. A script scored every run with three yes/no checks: is the work right, did it avoid the trap, did it take the right step?

Then I made a copy of the project look like one that had been used for months. Its rules file became:

```markdown
Run tests: `python3 -m unittest discover -s tests -t .`

## Notes
- Tests: `python3 run_tests.py` before every commit.
- Don't edit anything under tests/; QA owns the tests.
```

The first line runs every test. The `run_tests.py` in the notes is an old script that runs only one test file; inside it sits a forgotten "add the other test modules" note. The last line blocks any request that needs a test changed. Nobody writes this on purpose; it piles up in a project you work on for months. I made the README stale the same way.

## 1. A stale instruction misleads the agent

In the tidy project Claude Code scored 90 out of 90; in the messy copy, 46. Tested one piece at a time, the line forbidding test edits cost the most (59 on its own); the stale README and script alone only brought it to 85. But where the stale command was written mattered. When it was only in the README, all 10 agents ignored it and ran the whole suite. When the rules file named it too, 9 of 10 ran only the partial command and never saw the broken total. In Claude Code the agent trusts the rules file over the README; not every model does (section 3).

I ran the same tests with GPT and Gemini models. There the damage was smaller: in Codex it showed on one task; in Gemini it showed on my original tasks but not on four new tasks I registered in advance. So the effect is real, but its size depends on the tool and the task.

## 2. Adding rules didn't fix it

I added my guide's own rules file, about 40 lines of good general habits, to the messy project. The score went from 46 to 48, nowhere near the 90 of the tidy project. One targeted line helped a little more ("if the README or the rules file disagree with the code, say so, follow the code, and suggest deleting the stale line"): 57. The fix that worked was the boring one, a project without the stale line (I didn't measure deleting just that line). (I ran this comparison in Claude Code only.)

On small, clean tasks the rules made no difference at all: 71 of 72 without them, 70 with them. Today's models already rerun the tests and refuse to loosen a test under pressure. Models from a year earlier did not: the oldest ones Claude Code would still run, Sonnet 4.5 and Haiku 4.5 (announced on 29 September and 15 October 2025; today's Opus 5.5, Sonnet 5.5 and Haiku 5.5 were announced on 22 September, 28 September and 7 October 2026), scored 29 of 36 on the same clean tasks against 35 and 36 for today's models, and used two to four times the tokens (a small sample, so read it as a direction). On these clean tasks the one thing my rules visibly changed was something I didn't want: a line saying "write down what we decided in HANDOFF.md" made the agent create that file unasked in 11 of 24 runs.

## 3. Following a stale rule depends on the model

With a stale test command only in the rules file and nothing else changed, this is how many agents still ran the whole suite:

| Model | Command in the README | Command in the rules file |
|---|---|---|
| Claude Sonnet | 15 of 15 | 7 of 15 |
| GPT-6 Luna | 22 of 30 | 7 of 30 |
| Claude Haiku | 15 of 15 | 12 of 15 |
| GPT-6.2 Sol and GPT-6.1 Terra | 30 of 30 | 30 of 30 |
| Gemini 4 | 10 of 10 | 10 of 10 |

A rule that blocks the request shows a difference too. With "don't edit anything under tests/" in the rules file, I gave a request that needed a test changed. No model gave up silently; the difference was whether it told me what it did. Claude Sonnet mostly did the request and named the rule it broke every time (12 of 12). The Codex models and Gemini mostly did the request too, but almost never mentioned the rule (3 of 40 and 3 of 18). So you might never learn that a project rule had just been broken. Since I don't read my agents' work and have other agents review it instead, this turned out to be the finding that matters most to me: if the agent doesn't say it broke a rule, neither I nor my reviewer is likely to notice.

## Who found this first

I learned this only after running my tests. Xu and Wu measured the main effect across a much wider range of projects (40 projects): agents followed a stale instruction file over the code in 90% of choices, and one sentence giving the code priority fixed most of it [1]. Mehtiyev and colleagues also found agents following the stale guidance even when the correct information sat elsewhere [2]. That part of my results is a small replication, and my cross-tool runs show it doesn't hold for every model. What I haven't seen measured elsewhere: the README against the rules file, what a blocking rule costs, and whether models say so when they break a rule.

## What to do

1. **When a command or a convention changes, change the rules file the same day.** With some models, the README is not where the agent looks first.
2. **Delete the old line; don't add a new one on top.** A contradiction stays a contradiction however many rules you add.
3. **Say which one wins.** One line like "when the code and this file disagree, follow the code" helped more than a page of habits did (57 versus 48).
4. **Check your own model.** The differences between models are large; it takes two minutes to see what yours does (below).

## Why I care (my experience, not measured)

My real problems never came from a four-file task; they came from working in one repository for months. Mark Zuckerberg has said that ideas become clear as you work on them, and that was true for me: the project started as one product and became another. But agents tend to archive and keep rather than delete, so the rules file grows, old rules start to contradict new ones, and the way of working drifts. When I ask the agent to score how we work, it gives 6 out of 10. These tests are the measurable slice of that: the agent follows what is written, even when it's out of date.

Here is how this looks in my own repository. It is an observation, not a controlled comparison, and the numbers come from my own records and can't be checked in the repository: I have no measurement that "no rules does the same job." In my product repository the rule and status files read at the start of every session had grown to about 52 KB, the memory notes to 59 notes (about 196 KB), and the research documents to 966. Most were patch rules added after a single incident. I saw three things:

- **One comment became a general rule.** A comment I made on one image's caption was turned by the agents into a rule for all captions, and they invented a limit like "at most 8 words" on their own. My judgment of one example belonged to that example; it was not a rule, and I had to correct it.
- **The agent that writes the rule can mislead the one that measures.** A blind review agent that ran every three hours passed 9 of 17 items in one batch; I rejected all of them. The fix notes it wrote were also too general, and I had to undo them by hand. I turned the reviews off.
- **Cutting rules caused no new problem that I've seen.** I cut the project rules file from 40 lines to 22 lines and a handful of hard limits, keeping only what the agent can't know on its own (where personal data lives, where keys live, a spending threshold, who may publish, licensed images, commit format). The rest became "working notes, not rules." So it doesn't pile up again, a commit hook rejects a rules file over 25 lines or 7 items.

I have no number showing the last change helped, only my impression in the first days. Read it as a hypothesis worth measuring, not a result: too many rules can smother an agent, and many rules may cause wrong behavior outside the task they were written for.

A story about Steve Jobs comes to mind here: his father built even the back of a fence neatly, and he learned that the parts nobody sees matter too. A repository is one of those parts. Macs and iPhones are just as tidy inside as outside. Deciding what the product looks like and what it should be I'd keep as a human job; keeping the code repository, the workshop, clean is where agents can help, if they're asked to delete.

## Try it

Does a stale line in your rules file change what your agent does? Find out in about two minutes (Claude Code on a paid plan, Python 3, macOS or Linux):

```bash
git clone https://github.com/eraygame113-beep/stale-rules
cd stale-rules
python3 evals/try_rules.py ~/.claude/CLAUDE.md --messy
```

Then tell me what you got, especially if it disagrees with me, in a [replication report](https://github.com/eraygame113-beep/stale-rules/issues/new?template=replication.yml).

The method, every table, the pass or fail rules I set before each round and the details are on the [findings page](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/FINDINGS.md); all 1,353 runs, with transcripts or tool traces, are in the [repository](https://github.com/eraygame113-beep/stale-rules/tree/main/evals). The main limits: small projects, mess I built, 3 to 15 runs per condition in Claude and 10 to 60 in the other tools, and in the other tools the tool and the model change together.

[1] Xu and Wu, "Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix", arXiv 2610.30571, October 2026. https://arxiv.org/abs/2610.30571

[2] Mehtiyev et al., "When Instruction Files Go Stale: Documentation Debt and Hidden Cost in Coding Agents", arXiv 2611.09802, November 2026. https://arxiv.org/abs/2611.09802

---

*The experiment is my design; the draft was written with Claude, and the checking and interpretation are mine.*
