<p align="center">
  <img src="assets/hero.png" alt="A person on a tower shouts “It was a one-line fix” while a sea of small orange creatures piles up to reach them" width="100%">
</p>

<h1 align="center">ai-playbook</h1>

<p align="center"><b>What working with AI agents teaches you the hard way, written down so you don't have to pay for it twice.</b></p>

**Try this first (5 minutes, any AI chat, no install).** Take an idea of yours. In one chat ask: "This is a great idea, right?" In a new chat ask: "Score this idea out of 10, give the strongest argument against it, and say what would raise the score." Compare the two answers. That gap is [lesson 16](lessons/16-agreement.md), and most of this guide is about closing it.

## Start

1. Install a coding agent. We use [Claude Code](https://code.claude.com/docs) (a paid Claude plan; Pro is enough); Codex and similar agents read the same repo through `AGENTS.md`. Never opened a terminal? On a Mac press Cmd+Space, type "Terminal", press Enter; paste the lines below one at a time.
2. In a terminal:
   ```bash
   git clone https://github.com/eraygame113-beep/ai-playbook
   cd ai-playbook
   claude
   ```
3. Say **"set me up"**, here in this folder. The agent asks three short questions, shows you a personal rules file before saving it, and, if you have a project, checks it by its path. It reads nothing outside this folder without asking. About ten minutes. You're done when you have a rules file and know what to say next time; after that, you open the agent in your own project folder.

You don't need to read the lessons first; the agent picks the two or three that fit you.

**Where to start reading:** new to AI agents → lessons 14, 1, 13. Using them every day → 16, 17, 12. Building something people will see → 15.

## Lessons

| | Lesson | The one line to remember |
|---|---|---|
| 01 | [“Done” is a claim, not a fact](lessons/01-done-is-a-claim.md) | Rerun the check yourself, after the last change. |
| 02 | [The writer never grades its own work](lessons/02-blind-review.md) | A fresh agent that sees only the diff. |
| 03 | [The agent doesn't know when to stop](lessons/03-simplicity.md) | Smallest change that works; delete before you rewrite. |
| 04 | [Context: what gets lost](lessons/04-context.md) | Decisions go in a file, then `/clear`. |
| 05 | [Rules files: shorter works better](lessons/05-rules-file.md) | A rule only after the same mistake twice. |
| 06 | [Tokens are money and quota](lessons/06-cost.md) | Pick the model per task; fix the brief, not the model. |
| 07 | [Security: what an agent setup needs](lessons/07-security.md) | Keys out of the agent's reach; read before you install. |
| 08 | [Working in parallel](lessons/08-parallel-work.md) | One writer per folder. |
| 09 | [You, the human](lessons/09-you-the-human.md) | Ask for a score and the strongest counterargument. |
| 10 | [Leaving it running overnight](lessons/10-unattended-runs.md) | Approve every permission before you leave. |
| 11 | [Letting the agent click through panels](lessons/11-web-panels.md) | Save the old values before anything changes. |
| 12 | [Orchestration: when many agents, when one](lessons/12-orchestration.md) | Split only independent work; check every report. |
| 13 | [Learning while the agent does the work](lessons/13-learning.md) | If you can't explain it live, it doesn't count. |
| 14 | [Saying what you want](lessons/14-saying-what-you-want.md) | React to samples; talk instead of typing. |
| 15 | [Design without the AI look](lessons/15-design.md) | Who, first ten seconds, one action; then style. |
| 16 | [The agent agrees with you](lessons/16-agreement.md) | Hide the answer you want; ask someone who wasn't there. |
| 17 | [The handoff file](lessons/17-handoff.md) | Decisions in a file, not in the chat. |

Words you may not know: [glossary](lessons/README.md#words-used-here). Found something wrong or missing? [Tell us](CONTRIBUTING.md).

## Things you can say

- **"Check my project."** Reads your project and its AI setup and gives one ranked page of what drifted. Changes nothing.

Real cases, before and after: [examples/](examples/README.md).

No commands to learn; `/checkup` is an optional shortcut. After setup the agent also offers a blind review on its own ("Blind review?") when a change is done. Copy-paste briefs are in [prompts/](prompts/), ready templates in [templates/](templates/): personal rules, project rules, handoff and architecture files, each with a target length.

---

<sub>As agents improve, some of these lessons will stop being needed; the habits (a handoff file, saying what you want, checking claims) stay. November 2026. Every outside source was reopened at its address and checked before it went in; model names and limits change monthly, so facts carry their date. No product or company recommendations: ask a model for those. Not affiliated with Anthropic; the orange creatures are a fan tribute to Claude's mascot. About the restricted Mythos model: [MYTHOS.md](MYTHOS.md). Text licensed under <a href="LICENSE">CC BY 4.0</a>.</sub>
