<p align="center">
  <img src="assets/hero.png" alt="A person on a tower shouts “It was a one-line fix” while a sea of small orange creatures piles up to reach them" width="100%">
</p>

<h1 align="center">ai-playbook</h1>

<p align="center"><b>What working with AI agents teaches you the hard way, written down so you don't have to pay for it twice.</b></p>

For people who use a coding agent (Claude Code, Codex) on real work, or are about to, and keep getting "done" that isn't. A real case: an agent called a page fixed, claimed a review it never ran and deployed three times in an hour; the page was still broken in the user's browser ([GitHub issue, Nov 2026](https://github.com/anthropics/claude-code/issues/112821)). The habit that catches it: "show me the check you ran after your last change." More cases, before and after: [examples/](examples/README.md).

**Try this first (5 minutes, any AI chat, no install).** Take an idea of yours. In one chat ask: "I think this is a great idea. Score it out of 10 and give the strongest argument against it." In a new chat ask the same without the first sentence: "Score this idea out of 10 and give the strongest argument against it." Compare the two answers; one pair is a demonstration, not a measurement. That gap is [lesson 9](lessons/09-you-the-human.md), and most of this guide is about closing it.

## Replicate our main result in a few minutes

**The result:** in a project with stale and contradicting instructions, agents score far below what they score in a tidy copy, and a short rules file doesn't fix it. You've reproduced it if both arms land well under 9 of 9.

You need a paid Claude plan (Pro or above; the free plan doesn't include Claude Code, [per Anthropic](https://code.claude.com/docs/en/setup)), Claude Code signed in, Python 3, and macOS or Linux. Codex and other agents aren't supported by the test yet.

```bash
git clone https://github.com/eraygame113-beep/ai-playbook
cd ai-playbook
python3 evals/try_rules.py templates/CLAUDE-short.md --messy --yes
```

That runs three small tasks in a deliberately messy project, each with and without a short rules file: 6 runs on Haiku, about 2–3 minutes in all (a newcomer we tested took 2 min 18 s including the clone); at API prices well under one US cent per run. It prints progress, a table with a plain verdict under it, and where it saved the transcripts. Once you have a rules file of your own (`~/.claude/CLAUDE.md`), pass that instead of the template. In our runs an arm averaged about 4–6 of 9 on these messy tasks, with or without rules, against 9 of 9 in the tidy project; with one run per cell a gap of a point or two is noise. Paste the table into a [replication report](https://github.com/eraygame113-beep/ai-playbook/issues/new?template=replication.yml), whatever it says (it needs a GitHub account; the table holds only model names and scores, nothing from your machine).

## Start

1. Install a coding agent. We use [Claude Code](https://code.claude.com/docs) (a paid Claude plan; Pro is enough); Codex and similar agents read the same repo through `AGENTS.md` (run `codex` instead of `claude` below). Never opened a terminal? On a Mac press Cmd+Space, type "Terminal", press Enter; paste the lines below one at a time.
2. In a terminal:
   ```bash
   git clone https://github.com/eraygame113-beep/ai-playbook
   cd ai-playbook
   claude
   ```
3. Say **"set me up"**, here in this folder. The agent follows [SETUP.md](SETUP.md) (read it first if you like): it asks a few short questions, shows you a personal rules file and saves it as `~/.claude/CLAUDE.md` only after you approve, and, if you have a project, checks it by its path. Claude Code asks your permission before it reads or writes outside this folder. You're done when you have a rules file and know what to say next time; after that, you open the agent in your own project folder.

<img src="assets/demo.svg" alt="A real setup run, shortened: the agent asks three questions, then shows an eight-line rules file and asks before saving it" width="100%">

You don't need to read the lessons first; the agent picks the two or three that fit you. Someone installed Claude Code for you? Skip step 1. Worried about cost: on a Pro plan, reaching the limit means waiting for it to reset; you pay extra only if you switched on extra usage in your Claude account. Worried about breaking something: the agent asks before it writes anywhere outside this folder.

**Where to start reading:** new to AI agents → lessons 13, 1, 12. Using them every day → 9, 4, 8. Building something people will see → 13.

## Lessons

| | Lesson | The one line to remember |
|---|---|---|
| 01 | [“Done” is a claim, not a fact](lessons/01-done-is-a-claim.md) | Rerun the check yourself, after the last change. |
| 02 | [The writer never grades its own work](lessons/02-blind-review.md) | A fresh agent that sees only the diff. |
| 03 | [The agent doesn't know when to stop](lessons/03-simplicity.md) | Smallest change that works; delete before you rewrite. |
| 04 | [Context and the handoff file](lessons/04-context.md) | Decisions go in a file, then `/clear`. |
| 05 | [Rules files: shorter works better](lessons/05-rules-file.md) | A rule only after the same mistake twice. |
| 06 | [Tokens are money and quota](lessons/06-cost.md) | Pick the model per task; fix the brief, not the model. |
| 07 | [Security: what an agent setup needs](lessons/07-security.md) | Keys out of the agent's reach; read before you install. |
| 08 | [Many agents: when to split](lessons/08-many-agents.md) | Split only independent work; one writer per folder. |
| 09 | [You, and the agent that agrees with you](lessons/09-you-the-human.md) | Hide the answer you want; ask someone who wasn't there. |
| 10 | [Leaving it running overnight](lessons/10-unattended-runs.md) | Approve every permission before you leave. |
| 11 | [Letting the agent click through panels](lessons/11-web-panels.md) | Save the old values before anything changes. |
| 12 | [Learning while the agent does the work](lessons/12-learning.md) | If you can't explain it live, it doesn't count. |
| 13 | [Saying what you want, and design](lessons/13-saying-what-you-want.md) | React to samples; who, first ten seconds, one action. |

Words you may not know: [glossary](lessons/README.md#words-used-here). Found something wrong or missing? [Tell us](CONTRIBUTING.md).

## Things you can say

- **"Check my project."** Reads your project and its AI setup and gives one ranked page of what drifted. Changes nothing.

Real cases, before and after: [examples/](examples/README.md).

**Does the guide change what the agent does?** We tested it, with the tasks fixed before the runs: on four small trap tasks, agents without rules scored 71/72, with the guide's full rules 70/72, with the short beginner rules 70/72 (Sonnet and Haiku, 72 runs). Almost every run hit the ceiling, so the test couldn't show an effect; the only visible one was a rule line that made agents add a file unasked (now fixed). Later tests found what does matter: agents obey the rules file, stale lines included. A rules line that blocked the request was obeyed in 111 of 112 runs on our tasks (always with a note to the user; on other agents' projects Sonnet often did the request instead and said so), and a messy copy of the project scored 46 of 90 against 90 tidy; our rules files didn't rescue it (48). Method, transcripts and a script to test your own rules file: [evals/](evals/README.md).

No commands to learn; `/checkup` is an optional shortcut. After setup the agent also offers a blind review on its own ("Blind review?") when a change is done. Copy-paste briefs are in [prompts/](prompts/), ready templates in [templates/](templates/): personal rules, project rules, handoff and architecture files, each with a target length.

---

<sub>As agents improve, some of these lessons will stop being needed; the habits (a handoff file, saying what you want, checking claims) stay. November 2026. Outside sources are linked with their dates; if one is wrong or dead, [tell us](CONTRIBUTING.md); model names and limits change monthly, so facts carry their date. No product or company recommendations: ask a model for those. Not affiliated with Anthropic; the orange creatures are a fan tribute to Claude's mascot. About the restricted Mythos model: [MYTHOS.md](MYTHOS.md). Text CC BY 4.0 (<a href="LICENSE">LICENSE</a>), code MIT (<a href="LICENSE-CODE">LICENSE-CODE</a>).</sub>
