<p align="center">
  <img src="assets/hero.png" alt="A person on a tower calls out while a sea of small orange Claude creatures piles up to reach them" width="100%">
</p>

<p align="center"><img src="assets/logo.png" alt="ai-playbook logo" width="88"></p>

<h1 align="center">ai-playbook</h1>

<p align="center">
  <b>Lessons you only learn the hard way when you work with AI agents.</b><br>
  Written by someone who works with them every day and wrote down what went wrong.
</p>

<p align="center">
  <a href="#start-in-two-minutes">Start</a> ·
  <a href="LESSONS.md">Read the lessons</a> ·
  <a href="#what-it-does-for-you">What it does</a> ·
  <a href="#türkçe">Türkçe</a>
</p>

---

Writing code is becoming something everyone can do, the way using a computer did in the 2000s. What still separates professionals is knowing how to direct agents: how to brief them, check them, keep their context clean, keep costs down and keep them from breaking things. Models won't tell you most of this, because the lessons come from history they don't have.

## What it does for you

**1. Finds where your project has drifted.** Agents add and rarely delete. After a few weeks the rules file keeps growing, the handoff note never shrinks, old drafts and dead code stay, tests stop testing, and some setting quietly allows every command. `/checkup` reads your project and gives you one ranked page: what drifted, the evidence, and the fix. It changes nothing until you say yes.

**2. Sets up the way you work.** A short personal rules file we actually use (honest answers, no agreement reflex, scores out of 10, cheap models for research and strong ones for judgement), a project rules file with only what the agent can't find in the code, and a handoff file so a fresh session picks up where the last one stopped.

**3. Gives you a second pair of eyes on one subscription.** `/blind-review` hands your change to a fresh agent that sees only the diff, never your conversation. Haiku by default, Sonnet when money, security or data is involved.

**4. Teaches what models won't tell you.** [LESSONS.md](LESSONS.md): "done" is a claim, green tests that can't go red, agents that over-build, context, cost, security, parallel work. Each lesson cost us time or money first.

## Start in two minutes

1. You need a Claude account with a paid plan (Pro is enough). Install Claude Code by following its [official setup page](https://code.claude.com/docs).
2. Download this repository, then in a terminal:
   ```bash
   cd ai-playbook
   claude
   ```
3. Say **"set me up"**. The agent asks a few questions, sets up the files and skills above, and runs the first checkup on your project.

## What's inside

| | |
|---|---|
| **[LESSONS.md](LESSONS.md)** | Ten short sections of lessons learned the hard way |
| **[skills/checkup](skills/checkup/SKILL.md)** | `/checkup`: read-only health check of a project and its AI setup |
| **[skills/blind-review](skills/blind-review/SKILL.md)** | `/blind-review`: diff-only review by a fresh subagent |
| **[templates/CLAUDE.md](templates/CLAUDE.md)** | The personal rules file we use, ready to adapt |
| **[SETUP.md](SETUP.md)** | The one-time setup the agent follows |

## Who it's for

Students, and anyone who wants to work with AI agents at a professional level. It assumes you can open a terminal. It doesn't assume you can code.

## What it doesn't do

It is built around Claude Code, because that is what we use; most lessons apply to any coding agent. Beyond that it doesn't recommend products, companies or paid tools. Ask a model for those. Everything here is about ways of working.

## Türkçe

Bu depo, YZ ajanlarıyla nasıl çalışılacağını yaşanmış hatalar üzerinden anlatıyor. Claude Code ile açıp **"beni kur"** demen yeterli: ajan çalışma düzenini kurar, projendeki dağınıklığı ve riskli ayarları bulur, tek abonelikle kör denetim yapmayı sağlar.

---

<sub>Draft, November 2026. Model names and limits change monthly; dated facts carry their date. Not affiliated with Anthropic; the orange creatures are a fan tribute to Claude's mascot. Text licensed under <a href="LICENSE">CC BY 4.0</a>.</sub>
