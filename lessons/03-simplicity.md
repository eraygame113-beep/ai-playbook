# Simplicity: the agent doesn't know when to stop

- **Agents over-build.** State machines, abstraction layers, config systems nobody asked for. Ask for the smallest change that works, reuse what exists. Add a state machine only when retries, interruptions or outside events actually require one.
- **Fast-written repos rot fast.** After two weeks of agent commits we had two product lines side by side and 2,900 lines of unreachable code. Before rewriting anything, delete what can't run.
- **One fact, one home.** The same setting in seven places guarantees one is wrong. Same for rules: a rule lives in one file only.
- **Change only what was criticised.** "The first version was better, just fix the text" means keep the first version and fix the text.
