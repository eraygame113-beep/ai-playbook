# Leaving it running: nights and long sessions

The promise is that the agent works while you sleep. The usual reality is that it stopped at 00:14 on a permission prompt and waited seven hours. Most of what goes wrong overnight is boring and preventable.

**Before you leave**
- **Trigger every permission once.** Run each tool and command the job needs while you are still there (a test run, a browser step, a file write in the target folder) and approve it permanently for this project, so it lands in the project's permission allowlist. Allow the narrow command (your test command), not "everything". An approval covers the command, not what it runs: if your test script can change overnight, the approval now covers whatever it became, so prefer a separate working copy for the night. One unapproved prompt blocks the whole night: one person found their run stuck for six hours on a single command confirmation from 1 a.m. ([Nov 2026](https://note.com/bazuritai8/n/n8bf64f4e5a83)).
- **Keep the computer awake.** Sleep, a lid close or an update restart ends the session. Turn off sleep for the night and plug in the charger.
- **Write the job down, not in the chat.** A short task file: the goal, what "done" means, what not to touch, the budget. If the session summarises or restarts, the file is still there.
- **Set the limits in numbers.** How much it may spend, how many attempts per idea, when to stop. "Be careful with cost" is not a limit. For headless runs Claude Code has `--max-turns` and `--max-budget-usd`; Anthropic's pre-flight list is: what "done" means, how it checks, what it may touch, the caps, and who signs off at the end ([best practices](https://code.claude.com/docs/en/best-practices)).

**While it runs**
- **A status file, updated as it goes.** What it finished, what it is on, what is left. If it dies, the next session starts from that file instead of from zero.
- **A clear stop marker.** When it stops for any reason, it writes STOPPED and the reason at the top of the status file. Silence is the worst outcome: you can't tell "finished" from "crashed".
- **Don't stop and wait for an answer.** It takes the most reasonable option, marks it changeable, and collects questions for the morning. Only money, publishing and irreversible steps wait for you.
- **Stop safely near the quota** (see [lesson 6](06-cost.md)): finish the current small step, save, update the handoff, stop.
- **Stop on any bot or verification warning.** If a website shows an "are you a robot" check, a rate-limit page or an unusual-activity warning, the run stops there. Retrying gets the account flagged; the human decides in the morning.

**When the run is longer than one context**
- **Repeated compaction blurs things.** An orchestrator left alone for a night or a weekend fills its context and summarises itself again and again. In our experience, after many rounds of that the details go soft: decisions get vaguer, the agent re-checks what it already settled. Nobody is there to clear it.
- **Hand off instead of compacting.** At a threshold (for example when the context is mostly full), the orchestrator updates the [handoff file](17-handoff.md), writes STOPPED with the reason, and ends. Then a fresh session starts with one line: "Read HANDOFF.md and continue." It gets one clean page instead of a twentieth summary.
- **Let something small press the button.** That fresh start can be automated: a tiny watcher (a cheap model on the lowest effort, or a few lines of script) that notices the STOPPED marker and starts a new headless session, for example `claude -p "Read HANDOFF.md and continue"`. It needs no judgement, so it should cost almost nothing.
- **Only works if the handoff is good.** If the next session asks questions the handoff should have answered, fix the handoff template, not the agent.

**In the morning**
- **One-line summary first,** then details only if you ask: what got done, what failed, what needs your decision.
- **Check the claims.** "Done" overnight is still a claim (see [lesson 1](01-done-is-a-claim.md)). Rerun the one check that matters before you build on it.
