# One-time setup

What the agent does when the reader says "set me up". It runs once, so it lives here and not in CLAUDE.md.

1. Ask a few short questions: what they build, which plan they have (often a single Claude Pro plan), how much they want the agent to do alone, and how much they already know about AI agents (this decides how much you explain). Write nothing before this.
2. From `lessons/`, pick the lessons that fit their answers and explain each in a sentence or two.
3. **Personal rules:** offer `templates/CLAUDE.md` as their `~/.claude/CLAUDE.md` (it applies to every project). Adapt it to their answers, show it, write it only after they agree. If they already have one, show the difference instead.
4. **Skill:** offer to copy `skills/checkup` to `~/.claude/skills/`, so that "check my project" works in every project (`/checkup` is the same thing as a shortcut).
5. **Blind review:** explain it in two or three sentences: a fresh subagent sees only the diff, never this conversation, so it doesn't share the writer's assumptions and catches what the writer misses; it runs on a cheap model, so it costs little. Then ask when they want it offered: after every finished change, only for money, security or data changes, or never. Write their answer as the "Blind review" line in their personal rules (step 3). From then on you only ask "Blind review?" in one line at those moments.
6. **Their project:** if they have one, run the checkup on it now (ask for the path) and walk them through the top findings. Then help them write a short project CLAUDE.md with only what the agent can't find in the code: exact commands, decisions already made, what to ask before doing.
7. **Handoff:** create a handoff file in the project (decisions, open requests, next step) and explain the habit: update it when a block of work ends, then `/clear`. Once a week, say "check my project" and only delete.
