# Overnight run checklist

Go through this before you leave an agent working alone. The reasons are in [lesson 11](../lessons/11-unattended-runs.md).

**Before you leave**
- [ ] Every tool and command the job needs has been run once and approved.
- [ ] Sleep is off and the charger is in.
- [ ] A task file exists: goal, "done means", what not to touch, budget in numbers.
- [ ] The agent knows to write a status file as it goes.

**Paste this at the end of your instructions**

```text
You are working alone until morning.
- Keep STATUS.md updated: finished, current, left.
- Don't stop to ask. Pick the most reasonable option, note it as changeable, and list your questions at the end. Only money, publishing and irreversible steps wait for me.
- If you see a bot check, a rate-limit page or an unusual-activity warning, stop there.
- Near the usage limit, finish the current small step, save, and stop.
- Whenever you stop, for any reason, write "STOPPED: <reason>" at the top of STATUS.md.
- Start the morning report with one line: done, failed, needs my decision.
```

**In the morning**
- [ ] Read the one-line summary.
- [ ] Rerun the one check that matters before building on the result.
