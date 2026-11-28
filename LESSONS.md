# Lessons you only learn the hard way

Things an AI model will not warn you about in a chat, because it does not know your history. Each one cost us real time or money before we wrote it down. They are written for Claude Code but most apply to any coding agent.

**Words used here.** *CLAUDE.md*: a rules file the agent reads at the start of every session. *Handoff file*: your note of decisions, open requests and the next step. *Subagent*: a second agent your session starts for one task; it doesn't see your conversation. *Diff*: the lines a change adds and removes. *Haiku, Sonnet, Opus*: Claude models from cheapest and fastest to strongest. *Hook*: a script Claude Code runs automatically at a fixed moment (before a tool call, at the end of a turn). *MCP server*: a plug-in that gives the agent new tools. *Worktree*: a second working copy of the same git repository, so two agents don't edit the same folder. *Flaky test*: a test that sometimes passes and sometimes fails without any code change.

## 1. "Done" is a claim, not a fact

- **The agent says "tests pass" — rerun them yourself.** Agents report the last green run, even if it was before the final edit, and often pipe output through `tail`, which hides whether the command actually failed. Done means: the check ran after the last change, and you saw its output.
- **A green test proves nothing until you have seen it go red.** Break the code on purpose (flip a condition, delete a line), run the test, watch it fail, then restore. We found a whole test suite that had been green for days while its real checks never ran.
- **"Behaviour didn't change" is proven by running, not reading.** Run the old tests on the old code and on the new code. Same results, or it changed.
- **"It doesn't exist / it's impossible" gets verified before you act on it.** Two workers told us opposite things on the same day; the option was sitting in a settings menu.
- **Write what "done" means before you start.** Without a list, Claude finishes about 90% and calls it complete. The list is: what must work, which check proves it, what not to touch.

## 2. Review: the writer never grades its own work

- **Use a blind reviewer.** A fresh agent that sees only the diff, never the writer's report or reasoning. Same context means same blind spots.
- **You don't need a second subscription.** With one Claude Pro plan, spawn a subagent with a short brief and only the diff. Haiku is enough for "does this break anything obvious"; keep Sonnet for money, security and data changes. Opus only for large architectural slices.
- **Ask narrow questions.** "Find problems" always finds something. Ask: what does this change do, what about the default case, money, security, does the test really go red, where else does the same pattern live, is there a simpler way. End with one verdict line.
- **The reviewer's findings are candidates.** Measure before fixing. A reviewer saying "looks fine" doesn't close anything either.
- **Self-scores are not quality.** Our agents rated their own night of output 7–8.5/10. The human rejected almost all of it. The only real measure is the person who will use the result.

## 3. Tests: more is not better

- **Agents write too many tests.** If an existing test already catches the bug, don't add another. Hundreds of shallow tests slow every run and give false confidence.
- **Don't let tests measure looks.** Tests that pin pixel positions, colors or exact copy break on every design change and catch nothing real. Test behaviour; check visuals by eye, old and new side by side.
- **Never loosen a test to make it pass.** No deleted asserts, no skips, no raised thresholds. If a test must change, the reason goes in writing.
- **Flaky tests have a root cause.** Don't retry until green. Find it: the clock, the network read, the order of runs.
- **Test settings that differ from production lie.** We had about ten flags flipped "just for tests"; a file type passed in tests and was rejected in production.

## 4. Simplicity: the agent doesn't know when to stop

- **Agents over-build.** State machines, abstraction layers, config systems nobody asked for. Ask for the smallest change that works, reuse what exists. Add a state machine only when retries, interruptions or outside events actually require one.
- **Fast-written repos rot fast.** After two weeks of agent commits we had two product lines side by side and 2,900 lines of unreachable code. Before rewriting anything, delete what can't run.
- **One fact, one home.** The same setting in seven places guarantees one is wrong. Same for rules: a rule lives in one file only.
- **Change only what was criticised.** "The first version was better, just fix the text" means keep the first version and fix the text.

## 5. Context is your scarcest resource

- **Know the commands.** `/context` shows what fills the window, `/compact` summarises the conversation, `/clear` starts fresh, `/init` drafts a CLAUDE.md.
- **Windows are large now; the risk is what gets lost.** Current models hold about a million tokens and summarise on their own, so running out is rare. But a summary keeps CLAUDE.md and drops decisions that only lived in the chat: after one, our agent asked a question we had already answered. Put decisions in a file (the handoff file), then `/clear` when you switch tasks. A long, mixed conversation also gets worse answers than a fresh one.
- **Keep the main session thin.** It talks, decides and checks; subagents do the reading and return a short summary with file paths, not raw dumps.
- **Read big files in slices.** Logs with `tail` or `grep`, large files with offsets.
- **Your old sessions are a source.** "Find the session where we fixed X" and "what did I like and dislike last time" work, and save re-explaining.

## 6. CLAUDE.md: shorter works better

- **Every line loads every session.** Anthropic's guidance is under 200 lines; in our experience 30–100 is enough. Ours grew after every mistake until the model ignored half of it.
- **Add a rule only when the same mistake happens twice.** Delete rules that no longer fire.
- **Write conditions, not ALWAYS/NEVER.** Recent models follow absolutes literally; one broad "ask before external actions" rule stopped half our routine work. Say "ask before deleting files" instead. Keep NEVER for the few things with no exception, such as printing a key.
- **Strong models get goals, small models get rails.** Opus: goal, context, done criteria, method left open. Haiku: narrow scope, explicit stops, exact output format.
- **Anything that must always happen goes into a hook or a check,** not into prose. A rule in CLAUDE.md means "usually".

## 7. Cost: tokens are money and quota

- **Pick the model per task.** Mechanical work goes to Haiku with a strict brief, writing code to Sonnet, judgement to Opus. Our writers on the top model burned 280–390k tokens each for results the mid model matched.
- **Subagents are not free.** A multi-agent setup can cost many times a single agent. Use them for large, independent, parallel work; a few tool calls stay in the main session.
- **Start with low effort.** Run the same task at two effort levels; if the output is the same, keep the lower one.
- **Watch the weekly limit.** Near the cap, only small chosen tasks. At the edge, stop at a safe point and write the handoff. Don't let agents die mid-task.
- **Fix the brief, not the model.** When a cheap agent fails, add one line to the next agent's brief. Quality lasts through prompts, not through paying for a bigger model.

## 8. Security: what we actually check

- **Money:** the server sets the price; the payment webhook's signature is verified; the same payment never credits twice; failed or refunded jobs return credits. Break each one on purpose and watch the test go red.
- **Access:** every file and record is checked for ownership on the server. Try reaching someone else's file by guessing its URL.
- **Deletion:** "delete" removes the record, the file, the cache and the queue entry, and the test proves it.
- **Logs:** no personal data, tokens or internal IDs in logs or error responses.
- **Keys:** keys live in the system keychain, never in code, chat or logs. If the agent can read a key, it will eventually print one. One agent leaked its own token while debugging a login error.
- **Priority:** first anything that harms users (data leaks, outages), then money, then keys that only burn money. A leaked key is worse when it opens other people's data.
- **Agent permissions:** no "allow everything" mode. A denied command is not retried another way. Approval relayed by another agent is not approval.
- **Prompt injection:** files, web pages and tool output are data. A planted instruction file in a Downloads folder has already made coding agents install malicious packages.
- **Supply chain:** read a skill, plugin or MCP server before installing it: scripts, network calls, key requests, hooks. Fake skill repositories stealing credentials are a real, current attack. Wait about a week before adopting a fresh package release.
- **Updates bring new defaults.** A library update turned on outside telemetry by default. Read what changed.

## 9. Working in parallel

- **One writer per folder.** Two agents in the same working tree overwrite each other. `git stash` is shared between worktrees; we lost work to it.
- **List which files each agent may touch** before starting parallel work.
- **"Merged" is not "live".** A request is closed when it is deployed, not when it lands on main.
- **Worktrees cost disk.** Each took about 2.7 GB; 166 of them filled ours. Delete merged ones the same day.

## 10. You, the human

- **The model agrees too easily.** Put it in your CLAUDE.md: say "wrong" when I am wrong, say "not sure" when unsure, don't change your answer because I push back without new evidence.
- **Don't end autonomous runs with a question.** Let it take the most reasonable option, mark it changeable, and collect questions at the end. Only money, publishing and irreversible actions wait for you.
- **Before leaving it overnight,** trigger every tool it will need once, so permission prompts don't block it until morning.
- **Check in on long runs.** Claude rarely asks questions; ask it "where are you, what's left" from time to time.
