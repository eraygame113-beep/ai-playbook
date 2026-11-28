# One-time setup

Instructions for the agent when the reader asks to be set up. This runs once, so it lives here and not in CLAUDE.md.

1. Ask a few short questions: what they build, which plan they have (often a single Claude Pro plan), how much they want the agent to do alone. Write nothing before this.
2. From `LESSONS.md`, pick the lessons that fit their answers and explain each in a sentence or two.
3. Personal rules: offer `templates/CLAUDE.md` as their `~/.claude/CLAUDE.md` (it applies to every project). Adapt it to their answers, show it, and write it only after they agree. If they already have one, show the difference instead.
4. Project rules: if they have a project, help them write a short CLAUDE.md in its root with only what the agent can't find in the code: exact commands, decisions already made, what to ask before doing.
5. Handoff: create a handoff file in the project (decisions, open requests, next step) and explain the habit: update it when a block of work ends, then `/clear`.
