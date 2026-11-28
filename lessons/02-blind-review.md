# Review: the writer never grades its own work

- **Use a blind reviewer.** A fresh agent that sees only the diff, never the writer's report or reasoning. A reviewer that shares the writer's context shares its assumptions, so it misses the same mistakes.
- **You don't need a second subscription.** With one Claude Pro plan, spawn a subagent with a short brief and only the diff. Haiku is enough for "does this break anything obvious"; keep Sonnet for money, security and data changes. Opus only for large architectural slices.
- **Ask narrow questions.** "Find problems" always finds something. Ask: what does this change do, what about the default case, money, security, does the test really go red, where else does the same pattern live, is there a simpler way. End with one verdict line.
- **The reviewer's findings are candidates.** Measure before fixing. A reviewer saying "looks fine" doesn't close anything either.
- **Self-scores are not quality.** Our agents rated their own night of output 7–8.5/10. The human rejected almost all of it. The only real measure is the person who will use the result.
