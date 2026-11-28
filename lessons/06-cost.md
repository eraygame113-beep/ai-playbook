# Cost: tokens are money and quota

- **API price and plan quota are different budgets.** Per-task dollar figures (see [lesson 12](12-orchestration.md)) come from the API; on a subscription what you spend is your 5-hour and weekly limit. The best measure is your own: how often the result is accepted, at what cost, on your kind of task.
- **The same ladder in every tool** (November 2026; a rough match by each vendor's own role description, not a benchmark; names change, the tiers don't):

  | Job | Claude | OpenAI |
  |---|---|---|
  | Hardest, long, expensive-if-wrong | Fable | Astra |
  | Lead and judge, most of the time | Opus | Sol |
  | Everyday work with a clear scope | Sonnet | Terra |
  | Subagents: research, reading, mechanical work | Haiku | Luna |

  Cheaper models need narrower briefs: some follow loose instructions badly, so give them an exact scope and output format ([prompt](../prompts/subagent-brief.md)).
- **Pick the model per task.** In Claude Code, `/model` switches the model for the session; `/model sonnet` or `/model haiku` before a mechanical job is the cheapest habit there is. Mechanical work goes to Haiku with a strict brief, writing code to Sonnet, judgement to Opus. Our writers on the top model burned 280–390k tokens each for results the mid model matched.
- **Subagents are not free.** A multi-agent setup can cost many times a single agent. Use them for large, independent, parallel work; a few tool calls stay in the main session.
- **"Think hard" is just text; effort is the control.** Words like "think hard", "be thorough" or "keep going" don't change how much work the agent does, and "keep going" causes over-work. Effort decides how many files it reads and how much it checks; `max` tends to overthink ordinary tasks ([best practices](https://code.claude.com/docs/en/best-practices)).
- **Start with low effort.** Run the same task at two effort levels; if the output is the same, keep the lower one.
- **Watch the weekly limit.** Near the cap, only small chosen tasks. At the edge, stop at a safe point and write the handoff. Don't let agents die mid-task.
- **Fix the brief, not the model.** When a cheap agent fails, add one line to the next agent's brief. A better brief fixes the problem more cheaply than a bigger model.
