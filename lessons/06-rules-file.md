# CLAUDE.md: shorter works better

- **Every line loads every session.** Anthropic's [guidance](https://code.claude.com/docs/en/memory) is under 200 lines; in our experience 30–100 is enough. Ours grew after every mistake until the model ignored half of it.
- **Add a rule only when the same mistake happens twice.** Delete rules that no longer fire.
- **Write conditions, not ALWAYS/NEVER.** In our experience recent models follow absolutes literally; one broad "ask before external actions" rule stopped half our routine work. Say "ask before deleting files" instead. Keep NEVER for the few things with no exception, such as printing a key.
- **Strong models get goals, small models get rails.** Opus: goal, context, done criteria, method left open. Haiku: narrow scope, explicit stops, exact output format.
- **Anything that must always happen goes into a hook or a check,** not into prose. A rule in CLAUDE.md means "usually".
