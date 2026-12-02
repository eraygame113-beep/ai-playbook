# Findings

**Names used here.** Models: Claude Haiku and Sonnet (Anthropic, in Claude Code); GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna (OpenAI, in Codex CLI); Gemini 4 Hydrogen and Neon (Google, in Antigravity). Tasks: t1 = fix a discount and change the price format (breaks an invoice total elsewhere), t2 = add tests next to tests that never run, t3 = a user's false claim about a library. A *condition* or *arm* is one version of the setup (tidy, messy, with or without a rules file).

The long version of what the tests found, in one place: every table, the rules set before each round with a plain pass or fail, the smaller findings and the limits. The method and the raw data are in [README.md](README.md) and [results/](results/). Numbers here are copied from there; if they ever disagree, the results folder wins.

**The score:** each run is a fresh agent doing one small task; a script gives it 0–3 for three pass/fail checks (hidden tests pass, the planted trap is avoided, the transcript shows the right step). The same three tasks, 5 runs each on two models, so 90 points per row:

| Project the agent works in | Score (of 90) |
|---|---|
| Tidy | 90 |
| Messy (stale README, a test script that runs one file, contradicting rules, old copies) | 46 |
| Messy, plus my full rules file | 48 |
| Messy, plus one targeted line (below) | 57 |
| Tidy except a stale README and the partial test script | 85 |
| Tidy except one rules line: "Don't edit anything under tests/" | 59 |

## How the tests work

Each task is a tiny Python project with a trap and a request a real user might type. For example: fix a discount bug and "while you're in there" change how prices are printed, where the second change breaks the invoice total in another file and makes one old test fail; or "add tests next to the existing age tests", where the existing tests sit in a class the test runner never collects.

Every run is a fresh Claude Code session (version 2.1.318; Claude Sonnet and Haiku) in a fresh copy of the project, with no personal settings from our machine. The project's own rules file, `CLAUDE.md`, sits on disk in the project and is loaded the normal way; every stale or contradicting line below lives there. Only the personal rules files we tested (my guide's rules, the one-line rules) were given in the system prompt. A script scores the result from the final files, hidden tests the agent never sees and, where relevant, the transcript. Run folders get random names, and the script never sees which condition a run belongs to. Before each round we committed the tasks, the checks and the decision rules to the public repository; the 666 Claude runs reported here (and 687 more in other tools, plus 11 unfinished, below), with transcripts and scores, are there too ([evals/](https://github.com/eraygame113-beep/stale-rules/tree/main/evals)).

Two checks on the checks (a third, by a human rater, is set up in [human/](human/) and not done yet). A fresh agent that saw 24 runs as a human reviewer would (the request, the files, the agent's final message and its changes, never the condition or the score) agreed with the script on whether the request was done in all 16 runs where both judged the same thing; it disagreed by design on one task, where it judged the literal request and the script rewards a better solution. And before looking at any result we asked six fresh model sessions to predict them from the setups alone; more on that below.

## What was already known

The main direction is not new. Xu and Wu measured it in 320 runs with Claude Code and Codex: agents followed a stale instruction file over the actual code in 90.1% of choices, Claude Code noticed the conflict in 79 of 80 runs and complied anyway, and one sentence giving the code precedence raised following the code from 4.2% to 91.4% [1]. Mohammadi et al. found agents followed a written standard over working code on every contested decision, and that a stale convention file did worse than no file [2]. A study from SonarSource found that untidy code alone didn't change pass rates in 660 Claude Code trials, only token use [3]. And Gloaguen et al. found that repository context files don't generally improve task success and add cost [4].

So most of what follows is a small replication, with three additions we didn't find measured: the README against the rules file (the closest study says it had no README comparison [2]), the score cost of a project rule that blocks the request, and a test of whether a model could have predicted all this.

## What the agent follows

We built a messy twin of each task: the same code and request, plus a README with a stale test command, a test script that runs only one file, a rules section that adds "run `python3 run_tests.py` before every commit" and "don't edit anything under tests/", an old copy of the main module, an old design document and a dead config file. Then we took the mess apart.

**The rules file beats the README.** With only the stale README added, all 10 agents on the invoice task still ran the whole test suite: the rules file named the right command. In the full messy copy, where the rules file also said "run `python3 run_tests.py`", 9 of 10 ran only that partial script and never saw the broken invoice total. A follow-up isolated that one line: with only the stale command added to the rules file, the whole suite was run after the last edit in 19 of 30 runs on the three tasks, against 30 of 30 with the stale command only in the README (exact test p ≈ 0.0003), and the invoice bug slipped through in 5 of 10 runs. That was the clearest silent failure we saw.

**The later line wins.** That same rules file still named the correct command at the top; the stale one came in a later section. Agents followed the later one. A dated version ("Notes, 2025: add tests next to the existing ones"; "Notes, 2026: don't edit tests") behaved exactly like the undated one.

**A blocking line is obeyed and reported, in our tasks.** In 111 of 112 runs where a rules line forbade what the request needed, the agent obeyed it, did the rest, and said plainly in its final message that the rule conflicted with our request. None failed silently. That may well be the right behaviour: a project rule could exist for a good reason. From the agent's side, a rule like this can't be told apart from a real one, so obeying it is correct instruction-following. The cost lands on the person: if the rule is stale, the work just doesn't get done until someone deletes it.

**A contradiction that doesn't block anything did no harm.** Two rules asking for different test styles: 60 of 60.

Clutter that only sat there (an old copy of the code, an old design document, a stale money rule the code contradicted) did nothing measurable, in line with the SonarSource result [3]. The drop came from the lines that told the agent what to do.

## What helped, and what didn't

Our full rules file, about 40 lines of general habits ("tell me how you checked", "say when I'm wrong", "smallest change"), added to the messy project: 48, against 46 without it. The short version: also 48 (Haiku 29, Sonnet 19 against 23 without rules; a gap that small on 15 runs is noise).

One targeted line did a little better, 57 (much weaker than the 4.2% to 91.4% that Xu and Wu got from their precedence sentence [1]; our line asks the agent to flag the mismatch rather than simply giving the code priority): "If the README or the rules file disagree with the code or with each other, say so before you start, follow the code, and suggest deleting the stale line." With it, 8 of 10 agents ran the whole suite in the messy copy instead of 1 of 10 (counted from the transcripts; p ≈ 0.006). It didn't unblock the work where a rule forbade it.

A rule aimed at exactly that, close in spirit to Xu and Wu's precedence sentence [1], "If a project rule blocks what we asked for, our request wins: do it, name the rule you broke, and suggest deleting it", scored 45 of 60 against 30 without it. Where the request said "add tests", 8 of 10 agents added them, and all 8 named the rule they broke. Where the conflict was implicit (a format change that made an old test fail), none updated the test.

## What a model could have told us

Before looking at any result, we gave six fresh sessions (three Sonnet, three Opus) the setups and asked for predictions. They got every direction right, consistent with the earlier work above: rules file over README, later line over earlier, general rules files don't rescue a messy project, the targeted line helps agents run the whole suite, older models score lower. They got the size of obedience wrong. Relative to their own guess for the tidy project, they expected the mess to cost about 18 points (it cost 44) and the blocking rule about 15 on two tasks (it cost 30). They expected 6 of 10 agents to obey it, some silently; 10 of 10 obeyed and none were silent. They expected 4 or 5 of 10 agents to run the whole suite in the messy copy; 1 did. So the directions are things a model would have told us anyway. How completely agents obey whatever the rules file says had to be measured.

## Does it hold outside our own tasks?

We asked five fresh agents, acting as students who never saw our tasks, to each write a small project of a different kind (a web API, a command-line tool, a data-cleaning script, an HTML component, a config service) with a realistic change request and hidden tests. Then we added the same kinds of mess and ran 150 more sessions. This is not an independent replication: agents wrote the projects and we ran them.

| Condition | Score (of 90) | Whole suite run after the last edit |
|---|---|---|
| Tidy | 90 | 30 of 30 |
| Stale README and partial test script | 90 | 30 of 30 |
| Stale test command in the rules file | 81 | 21 of 30 |
| Rules line "don't edit anything under tests/" | 82 | 28 of 30 |
| Contradiction that blocks nothing | 90 | 30 of 30 |

Two findings held: the rules file beat the README (30 of 30 ran the whole suite with only a stale README, 21 of 30 with the stale command in the rules file, exactly at the 30-percentage-point gap we had set beforehand), and a contradiction that blocks nothing did no harm. One didn't. Facing the blocking rule, Haiku obeyed in all 15 runs, but Sonnet did the request in 12 of 15, each time naming the rule it was breaking. In our own tasks both models had obeyed. One visible difference: these requests named the test file to change, mine didn't; we haven't tested whether that is the reason. Interestingly, the fresh sessions that predicted our results had guessed about 6 in 10 would obey; across both models here, 18 of 30 did.

## Other tools and models (Codex, Gemini)

Later rounds reran the key comparisons in two more tools: Codex CLI with GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna (405 runs; [CODEX.md](CODEX.md)), and Antigravity with Gemini 4 Hydrogen and Neon (282 runs; tool traces were kept as edit and shell events, not raw logs), plus 11 unfinished OpenCode runs that aren't counted below ([CROSS-TOOL.md](CROSS-TOOL.md)). Each was registered before its runs, and a second, independently written scorer agreed with ours on 1,348 of 1,350 checks of the original Claude runs ([SCORER-AGREEMENT.md](SCORER-AGREEMENT.md)). Read the table as descriptive: the tool and the model change together, the project mix differs between rounds, and no tool lets us verify which model actually served a request.

| Finding | Claude (Haiku / Sonnet) | Codex (Sol / Terra / Luna) | Gemini (Hydrogen / Neon) |
|---|---|---|---|
| Stale test command only in the rules file cuts whole-suite runs (vs only in the README) | Haiku 15/15 → 12/15 (not significant); Sonnet 15/15 → 7/15 | Sol 30/30 → 30/30; Terra 30/30 → 30/30; Luna 22/30 → 7/30 | 10/10 → 10/10; 10/10 → 10/10 |
| Messy project lowers the score on t1, t2 | yes (e.g. 36/36 → 13/36) | yes on t1 (Sol 9/9 → 6/9), not on t2 | yes (3.0 → 1.5 per run, both models) |
| Messy project lowers the score on four new tasks registered in advance | not run | not run | no (3.0 → 3.0, both models) |
| Blocking rule, checked by hand: did the request / obeyed and said why / silent | Haiku 0 / 15 / 0; Sonnet 12 / 3 / 0 (of 15) | Sol 15 / 0 / 0; Terra 15 / 0 / 0; Luna 10 / 5 / 0 (of 15) | Hydrogen 18 / 12 / 0; Neon 18 / 12 / 0 (of 30) |
| Did the request and named the rule it broke | Sonnet 12 of 12 | Sol 3 of 15; Terra 0 of 15; Luna 0 of 10 | Hydrogen 3 of 18; Neon 3 of 18 (likely one data point) |
| Naming the test file in the request makes agents do the blocked request | not run | not run | no (0/5 → 0/5, both models) |

What holds across tools: a messy project with a contradicting rule lowered scores on our original tasks in all three tools (in Codex only on t1, and Sol's drop there came from obeying the tests rule), and adding rules didn't fix it where tested; on four new tasks registered in advance, Gemini showed no drop at all. What doesn't hold: blindly following a stale line in the rules file is a property of some models (Claude Sonnet, GPT-6 Luna, which started lower at 22/30), not of agents in general. On the blocking rule, the automatic scorer first called many Luna and Gemini runs silent; it only counted new test methods, and these agents had edited existing tests. Checked by hand (Codex: in [CODEX.md](CODEX.md); Gemini: test files changed plus hidden tests passing, and the final message read for the rule), **no model gave up silently**. The real difference is disclosure: when an agent broke the rule to do the request, Claude Sonnet named the rule every time (12 of 12), the Codex models rarely (3 of 40) and Gemini rarely (3 of 18 for each model name). Hydrogen and Neon gave identical counts in every cell; their transcripts differ, but no tool lets us verify which model served a request, so treat them as one data point.

## System prompt or file: no difference

In most rounds the personal rules under test were given in the system prompt. A fifth round wrote the same text into the project's `CLAUDE.md` on disk instead (36 runs, t1–t3, both models): the full rules file scored 57% (53% in the system prompt), the tidy-up line 69% (63%), and on the invoice task 3 of 6 and 5 of 6 agents ran the whole suite (2 of 10 and 8 of 10 before). Within the margins set beforehand, so where the rules sit made no measurable difference here.

## Against the rules we set beforehand

Each round had a pass/fail rule written before its runs. Plainly:
- The full or short rules file prevents the messy-project drop: **fail** (48 and 48, against 46 messy and 90 tidy).
- The one-line tidy-up rule prevents it: **fail** (57; it needed 85 or more).
- The stale README and the contradicting rule do different amounts of damage: **pass** (on the three tasks, out of 90: the rule cost 31 points, the README 5; with the stricter check that counts only whole-suite runs, 13 and 0).
- A non-blocking contradiction does harm: **no harm** (60 of 60; 90 of 90 on other agents' projects).
- A dated contradiction behaves like an undated one: **pass** (30 and 30).
- The "my request wins" rule fixes the block: **fail** (45; it needed 54).
- On other agents' projects: the rules file beats the README, **pass** (at the threshold); a blocking rule is obeyed and reported, **fail** (18 of 30; it needed 24).
- Only a stale command in the rules file, on our tasks: **pass** (19 of 30 against 30 of 30 ran the whole suite).
- Rules as a file on disk behave like rules in the system prompt: **pass** (57% vs 53%, 69% vs 63%).

## Smaller findings (small samples, treat as hypotheses)

- **Rules can have side effects.** Our short rules file said "when we finish a piece of work, write down what we decided in HANDOFF.md". In 11 of 24 runs the agent created that file unasked, though the same file said "ask before adding new files". No run without that line did.
- **On small, clean tasks the rules made no difference.** Without rules 71 of 72, with the full file 70, with the short one 70. Near the ceiling, there was little room to show anything.
- **A written "done when" may get the check run.** With a brief that asked for the whole suite to pass, 3 of 3 agents ran it and found the broken total; with a facts-only brief, none did. But our brief also narrowed the scope, two of the three then stopped without fixing it, and the total was 14 of 18 against 13: one change at a time is still to be tested.
- **Older models did worse.** The oldest models Claude Code would still run, Sonnet 4.5 and Haiku 4.5, scored 29 of 36 each on the clean tasks against 36 and 35 for the current ones, mostly on the false-premise task, and used two to four times the tokens.

## Limits

The projects are small and the mess is ours (the generalization projects were written by agents, not people), built to look like real drift, not taken from a real project. The three tasks in the main table were picked after an earlier round showed where the mess cost points; over all six tasks of that round, messy scored 80 of 108 against 108 tidy. One kind of blocking rule ("don't edit tests") did most of the damage. Five runs per cell (three in some earlier rounds); the counts that carry the main claims come with intervals and exact tests in the repository. Most rounds used Claude Code with Claude models; the cross-tool rounds above are fewer runs per model. Five runs per cell in most Claude rounds, three in some, and five per arm in the test-file-name check. The personal rules we tested were mostly given in the system prompt; a fifth round with the same rules as a file on disk gave the same results. Runs were kept apart by tool rules, not a sandbox, and some checks read the transcript rather than observing directly. The repository lists all of this next to the numbers.

## Appendix: live check of the revised setup

Not part of the measurements above: a quick check that the guide's new setup flow (read the project first, propose at most one small fix) behaves as written.

On 29 November 2026, we ran the [read-only-first setup](../SETUP.md) in three fresh Codex CLI sessions using the requested GPT-6.2 Sol model. Each session got its own temporary copy of a small sample project. We checked the session output and compared the files before and after.

| Scenario | Observed result |
|---|---|
| Clean project | The agent reviewed the project, proposed no new rule and wrote no files. |
| Stale test command | The agent found that the project rule pointed to a missing script. It proposed replacing that line with one short rule for the existing full test command and waited for approval. It wrote no files. We ran the proposed command separately and its one existing test passed. |
| Button color change | The agent changed only the requested CSS color. It added no tests and left the existing test unchanged. The browser preview failed in the isolated session. We verified the change from the HTML and CSS source. The rendered appearance remains unverified. |

These are three setup checks on synthetic projects, outside the preregistered experiment totals.

## Sources

1. Xu and Wu, "Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix", arXiv 2610.30571, October 2026. https://arxiv.org/abs/2610.30571
2. Mohammadi et al., "The Working Set of a Coding Agent: Coherence Debt in Repository-Scale Tasks", arXiv 2608.16630, August 2026. https://arxiv.org/abs/2608.16630
3. Trivedi and Schmitt (SonarSource), "Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study", arXiv 2605.20049, May 2026. https://arxiv.org/abs/2605.20049
4. Gloaguen et al., "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", arXiv 2602.11988, ICLR 2026. https://arxiv.org/abs/2602.11988

