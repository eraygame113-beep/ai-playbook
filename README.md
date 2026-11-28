<p align="center">
  <img src="assets/hero.png" alt="A person on a tower calls out while a sea of small orange Claude creatures piles up to reach them" width="100%">
</p>

<h1 align="center">ai-playbook</h1>

<p align="center">
  <b>Lessons you only learn the hard way when you work with AI agents.</b><br>
  Written by someone who works with them every day and wrote down what went wrong.
</p>

<p align="center">
  <a href="#start-in-two-minutes">Start</a> ·
  <a href="LESSONS.md">Read the lessons</a> ·
  <a href="#whats-inside">What's inside</a> ·
  <a href="#türkçe">Türkçe</a>
</p>

---

Writing code is becoming something everyone can do, the way using a computer did in the 2000s. What still separates professionals is knowing how to direct agents: how to brief them, check them, keep their context clean, keep costs down and keep them from breaking things. Models won't tell you most of this, because the lessons come from history they don't have.

## Start in two minutes

1. You need a Claude account with a paid plan (Pro is enough). Install Claude Code by following its [official setup page](https://code.claude.com/docs).
2. Download this repository, then in a terminal:
   ```bash
   cd ai-playbook
   claude
   ```
3. Say **"set me up"**.

The agent asks a few questions, then helps you write two files for your own project: a short **CLAUDE.md** (the rules the agent reads at the start of every session) and a **handoff file** (decisions, open requests and the next step, so a fresh session can pick up where the last one stopped). It uses only the lessons that fit you.

Prefer to read? Go straight to **[LESSONS.md](LESSONS.md)**.

## What's inside

| | |
|---|---|
| **[LESSONS.md](LESSONS.md)** | Ten short sections: "done" is a claim · blind review on a single subscription · tests · simplicity · context · CLAUDE.md · cost · security · parallel work · you, the human |
| **[templates/CLAUDE.md](templates/CLAUDE.md)** | The personal rules file we actually use, ready to adapt: short answers, honesty (no agreement reflex, scores out of 10), plans, agents, context, safety |
| **[SETUP.md](SETUP.md)** | The one-time setup the agent follows when you say "set me up" |

## Who it's for

Students, and anyone who wants to work with AI agents at a professional level. It assumes you can open a terminal. It doesn't assume you can code.

## What it doesn't do

It is built around Claude Code, because that is what we use; most lessons apply to any coding agent. Beyond that it doesn't recommend products, companies or paid tools. Ask a model for those. Everything here is about ways of working.

## Türkçe

Bu depo, YZ ajanlarıyla nasıl çalışılacağını yaşanmış hatalar üzerinden anlatıyor. Claude Code ile açıp **"beni kur"** demen yeterli; ajan seninle Türkçe konuşur ve kendi projen için kısa bir CLAUDE.md ile devir dosyası hazırlar.

---

<sub>Draft, November 2026. Model names and limits change monthly; dated facts carry their date. Not affiliated with Anthropic; the orange creatures are a fan tribute to Claude's mascot. Text licensed under <a href="LICENSE">CC BY 4.0</a>.</sub>
