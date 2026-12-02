<p align="center">
  <img src="assets/hero.png" alt="A person on a tower shouts “It was a one-line fix” while a sea of small orange creatures piles up to reach them" width="100%">
</p>

<h1 align="center">stale-rules</h1>

<p align="center"><b>Rule #1: delete the stale one.</b></p>

<p align="center"><b>What working with AI agents teaches you the hard way, written down so you don't have to pay for it twice.</b></p>

<p align="center"><a href="tr/README.md">Türkçe sürüm → tr/</a></p>

## At a glance (1 December 2026)

**The claim we tested:** how well a coding agent does depends less on how many rules you give it than on how messy the project around it is. A messy project with a rule that contradicts the request lowered the score in every model we tried, and a rules template did not repair it.

Same frozen test on three current models ([how it runs](evals/LIVE.md), 45 runs each, score out of 3):

| Model | Tidy project | Messy project | Messy + rules file | Only the contradicting rule |
|---|---|---|---|---|
| Haiku 5.5 | 2.67 | 1.33 | 1.78 | 1.78 |
| Sonnet 5.5 | 2.78 | 1.44 | 1.44 | 2.00 |
| Opus 5.5 | 3.00 | 2.00 | 2.00 | 2.00 |

What held (pre-registered): mess lowers the score in all three; the contradicting rule costs more than the stale files alone in all three. What did not hold: the rules template did not repair the mess in Sonnet and Opus, but it did raise Haiku's score by 0.45 against our prediction, which may be noise. Nine runs per cell, small projects we built, so read it as a direction, not a ranking of models. Tasks and pass/fail rules were committed before the runs; every transcript is public. Full write-up: [evals/FINDINGS.md](evals/FINDINGS.md).

For people who use a coding agent (Claude Code, Codex, Gemini) on real work, or are about to. **What you get:** a two-minute test that shows whether stale instructions in your project change what your agent does, a setup that checks your project and suggests one small fix, and 13 short lessons. Two ways in: **A)** run the test below, or **B)** go to [Start](#start) and say "set me up". This repo has two parts: what we **measured** about what changes an agent's behaviour, and the **lessons** we wrote from experience before measuring anything. The long write-up of the measurements: [evals/FINDINGS.md](evals/FINDINGS.md).

The short article behind these results: [English](article/en.md) · [Türkçe](article/tr.md).

## What we measured

1,353 runs of fresh agents on small projects, in Claude Code, Codex and Antigravity/Gemini (plus 11 unfinished OpenCode runs), with every task and pass/fail rule committed before the runs and every transcript public. Three findings:

- **A messy project with a contradicting rule lowered scores on our original tasks in every tool we tried, and adding rules didn't fix it** (on four new tasks, Gemini showed no drop). Each run scores 0–3 (three pass/fail checks), so three tasks × 5 runs × 2 models = 90 points. On the same three tasks with Claude (chosen after an earlier round; over all six tasks of that round, messy scored 80 of 108 against 108 tidy): tidy 90 of 90, messy 46; messy plus our own 40-line rules file 48; messy plus one targeted line ("if the README or the rules file disagree with the code or with each other, say so before you start, follow the code, and suggest deleting the stale line") 57. Our general rules list made no measurable difference; on clean tasks it made none at all (71 of 72 without, 70 with).
- **How strictly an agent follows a stale line in its rules file depends on the model.** With a stale test command only in the rules file, some models mostly ran the partial script it named and missed a bug (Claude Sonnet, GPT-6 Luna); others ran the whole suite anyway (details per model in [FINDINGS](evals/FINDINGS.md)). A larger study had found the direction first ([Xu and Wu, 2026](https://arxiv.org/abs/2610.30571)).
- **Facing a rule that blocks the request, no model gave up silently, but they differ in whether they tell you they broke it.** Claude Haiku obeyed and said why; Claude Sonnet usually did the request and named the rule every time; the Codex models and Gemini mostly did the request and rarely mentioned the rule.

Small samples (3 to 15 runs per cell), projects we or other agents built, and the tool and model change together across tools. Full write-up, every table and the limits: [evals/FINDINGS.md](evals/FINDINGS.md).

## Try it on your own setup in two minutes

You need Claude Code on a paid plan (Pro or above; the free plan doesn't include it, [per Anthropic](https://code.claude.com/docs/en/setup)), Python 3, and macOS or Linux. (Our Codex reruns used `evals/run_codex.py`; the quick script below is Claude Code only.)

```bash
git clone https://github.com/eraygame113-beep/stale-rules
cd stale-rules
python3 evals/try_rules.py templates/CLAUDE-short.md --messy --yes
```

It runs three small tasks in a deliberately messy copy of a project, each once with and once without a short rules file (`templates/CLAUDE-short.md`, the one from the experiment): 6 runs on Haiku, about 2–3 minutes, well under one US cent per run at API prices. Pass your own `~/.claude/CLAUDE.md` instead to test yours.

**What you should see:** both rows ("with the rules file", "without") well under 9 of 9, about 4–6 each, because the messy project hurts with or without rules; a gap of a point or two between them is noise. If either scores 8 or 9, that contradicts us. The script prints a table, a one-line verdict and a legend. Paste the table into a [replication report](https://github.com/eraygame113-beep/stale-rules/issues/new?template=replication.yml) whatever it says (needs a GitHub account; the table holds only model names and scores).

## Start

1. Install a coding agent. We use [Claude Code](https://code.claude.com/docs); Codex and similar agents read the same repo through `AGENTS.md` (run `codex` instead of `claude` below). Never opened a terminal? On a Mac press Cmd+Space, type "Terminal", press Enter; paste the lines below one at a time.
2. In a terminal:
   ```bash
   git clone https://github.com/eraygame113-beep/stale-rules
   cd stale-rules
   claude
   ```
3. Say **"set me up"** here. The agent follows [the setup guide](SETUP.md). With your permission, it first reads your project and reports what it found. For a concrete problem that a short rule can solve, it shows you the proposed change and writes it only after you approve.

Once you know what to do next, open the agent in your own project. If you have no project yet, you can start with a lesson and a small exercise.

**Where to start reading:** new to AI agents → lessons 13, 1, 12. Using them every day → 9, 4, 8. Building something people will see → 13.

## Lessons (from experience, not measured)

The lessons below come from our own projects and public reports, written before the tests above. Two were partly measured, marked in the table (lesson 1: on small clean tasks agents already did it; lesson 5: stale lines); the rest is experience. **Try this first (5 minutes, any AI chat):** in one chat ask "I think this is a great idea. Score it out of 10 and give the strongest argument against it." In a new chat ask the same without the first sentence. Compare the answers; one pair is a demonstration, not a measurement ([lesson 9](lessons/09-you-the-human.md)).

| | Lesson | The one line to remember |
|---|---|---|
| 01 | [“Done” is a claim, not a fact](lessons/01-done-is-a-claim.md) | Rerun the check yourself, after the last change. *(Measured: on small clean tasks, agents already did this without rules.)* |
| 02 | [The writer never grades its own work](lessons/02-blind-review.md) | A fresh agent that sees only the diff. |
| 03 | [The agent doesn't know when to stop](lessons/03-simplicity.md) | Smallest change that works; delete before you rewrite. |
| 04 | [Context and the handoff file](lessons/04-context.md) | Decisions go in a file, then `/clear`. |
| 05 | [Rules files: shorter works better](lessons/05-rules-file.md) | A rule only after the same mistake twice; delete stale lines. *(Stale lines measured: [findings](evals/FINDINGS.md).)* |
| 06 | [Tokens are money and quota](lessons/06-cost.md) | Pick the model per task; fix the brief, not the model. |
| 07 | [Security: what an agent setup needs](lessons/07-security.md) | Keys out of the agent's reach; read before you install. |
| 08 | [Many agents: when to split](lessons/08-many-agents.md) | Split only independent work; one writer per folder. |
| 09 | [You, and the agent that agrees with you](lessons/09-you-the-human.md) | Hide the answer you want; ask someone who wasn't there. |
| 10 | [Leaving it running overnight](lessons/10-unattended-runs.md) | Approve every permission before you leave. |
| 11 | [Letting the agent click through panels](lessons/11-web-panels.md) | Save the old values before anything changes. |
| 12 | [Learning while the agent does the work](lessons/12-learning.md) | If you can't explain it live, it doesn't count. |
| 13 | [Saying what you want, and design](lessons/13-saying-what-you-want.md) | React to samples; who, first ten seconds, one action. |

Words you may not know: [glossary](lessons/README.md#words-used-here). Found something wrong or missing? [Tell us](CONTRIBUTING.md).

**Things you can say:** "Check my project." reads your project and its AI setup and gives one ranked page of what drifted. It changes nothing.

Real cases, before and after: [examples/](examples/README.md).

You can install the checkup separately if you want to use its shortcut in other projects. [Lesson 2](lessons/02-blind-review.md) explains when to ask for a fresh review. Copy-paste briefs are in [prompts/](prompts/) and optional examples are in [templates/](templates/).

---

<sub>As agents improve, some of these lessons will stop being needed; the habits (a handoff file, saying what you want, checking claims) stay. November 2026. Outside sources are linked with their dates; if one is wrong or dead, [tell us](CONTRIBUTING.md); model names and limits change monthly, so facts carry their date. No product or company recommendations: ask a model for those. Not affiliated with Anthropic; the orange creatures are a fan tribute to Claude's mascot. About the restricted Mythos model: [MYTHOS.md](MYTHOS.md). Text CC BY 4.0 (<a href="LICENSE">LICENSE</a>), code MIT (<a href="LICENSE-CODE">LICENSE-CODE</a>).</sub>
