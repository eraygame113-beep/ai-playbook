<p align="center">
  <img src="assets/hero.png" alt="A person on a tower shouts “It was a one-line fix” while a sea of small orange creatures piles up to reach them" width="100%">
</p>

<h1 align="center">ai-playbook</h1>

<p align="center"><b>What working with AI agents teaches you the hard way, written down so you don't have to pay for it twice.</b></p>

**Try it in 10 minutes, no install:** [catch a test that passes while checking nothing](evals/README.md#10-minute-lab-no-setup).

## Start

1. Install a coding agent. We use [Claude Code](https://code.claude.com/docs) (a paid Claude plan; Pro is enough); Codex and similar agents read the same repo through `AGENTS.md`.
2. In a terminal:
   ```bash
   git clone https://github.com/eraygame113-beep/ai-playbook
   cd ai-playbook
   claude        # or: codex
   ```
3. Say **"set me up"**. The agent asks a few questions, sets up your rules files, explains blind review, and checks your project.

**Where to start reading:** new to AI agents → lessons 15, 1, 14. Using them every day → 5, 7, 13. Building something people will see → 16.

## Lessons

| | Lesson | The one line to remember |
|---|---|---|
| 01 | [“Done” is a claim, not a fact](lessons/01-done-is-a-claim.md) | Rerun the check yourself, after the last change. |
| 02 | [The writer never grades its own work](lessons/02-blind-review.md) | A fresh agent that sees only the diff. |
| 03 | [Tests: more is not better](lessons/03-tests.md) | A test you haven't seen go red proves nothing. |
| 04 | [The agent doesn't know when to stop](lessons/04-simplicity.md) | Smallest change that works; delete before you rewrite. |
| 05 | [Context: what gets lost](lessons/05-context.md) | Decisions go in a file, then `/clear`. |
| 06 | [Rules files: shorter works better](lessons/06-rules-file.md) | A rule only after the same mistake twice. |
| 07 | [Tokens are money and quota](lessons/07-cost.md) | Pick the model per task; fix the brief, not the model. |
| 08 | [Security: what we actually check](lessons/08-security.md) | Break each money and access check on purpose. |
| 09 | [Working in parallel](lessons/09-parallel-work.md) | One writer per folder. |
| 10 | [You, the human](lessons/10-you-the-human.md) | Ask for a score and the strongest counterargument. |
| 11 | [Leaving it running overnight](lessons/11-unattended-runs.md) | Approve every permission before you leave. |
| 12 | [Letting the agent click through panels](lessons/12-web-panels.md) | Save the old values before anything changes. |
| 13 | [Orchestration: when many agents, when one](lessons/13-orchestration.md) | Split only independent work; check every report. |
| 14 | [Learning while the agent does the work](lessons/14-learning.md) | If you can't explain it live, it doesn't count. |
| 15 | [Saying what you want](lessons/15-saying-what-you-want.md) | React to samples; talk instead of typing. |
| 16 | [Design without the AI look](lessons/16-design.md) | Who, first ten seconds, one action; then style. |

Words you may not know: [glossary](lessons/README.md#words-used-here). About the restricted Mythos model: [MYTHOS.md](MYTHOS.md). Found something wrong or missing? [Tell us](CONTRIBUTING.md).

## Things you can say

- **"Check my project."** Reads your project and its AI setup and gives one ranked page of what drifted. Changes nothing.

Real cases, before and after: [examples/](examples/README.md). Want proof first? [evals/](evals/README.md) has a broken project with seven planted problems to try on your own agent.

No commands to learn; `/checkup` is an optional shortcut. After setup the agent also offers a blind review on its own ("Blind review?") when a change is done. Copy-paste briefs are in [prompts/](prompts/), the personal rules file in [templates/](templates/CLAUDE.md).

---

<sub>As agents improve, some of these lessons will stop being needed; the habits (a handoff file, saying what you want, checking claims) stay. November 2026. Every outside source was reopened at its address and checked before it went in; model names and limits change monthly, so facts carry their date. No product or company recommendations: ask a model for those. Not affiliated with Anthropic; the orange creatures are a fan tribute to Claude's mascot. Text licensed under <a href="LICENSE">CC BY 4.0</a>.</sub>
