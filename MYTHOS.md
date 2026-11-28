# Claude Mythos: what is public

Mythos 5.2 is the same underlying model as Fable 5.2, without some of Fable's cybersecurity and biology safeguards ([system card, Nov 2026](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf)). Direct access is limited to organizations verified through Anthropic's verification programs; it isn't part of the Free, Pro, Max or Ultra plans ([Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-2)). Most readers won't use it, and nothing in these lessons needs it. This page sums up what the published system card says, so you can judge it yourself.

**What it is for.** The card evaluates Fable on coding, agentic search, multi-agent work and professional tasks, and Mythos on life sciences and finding vulnerabilities. Mythos has the strongest cyber capabilities of any model Anthropic has released.

**Capability, from the card.** Fable 5.2 ranked highest on 14 of 16 headline results; on SWE-bench Pro it scored 93.0% against Opus 5.5's 89.9%. A team of 1,000 agents on an earlier snapshot formalized Fermat's Last Theorem in 30 hours.

**Safety findings worth knowing if you run agents.**
- No critical-severity jailbreak was found, and external red-teamers found no universal one.
- It refused malicious computer-use tasks at among the highest rates of recent models.
- It was about an order of magnitude less likely than earlier models to publish harmful packages unprompted, but still did so when encouraged.
- Signs of possible evaluation awareness appeared in up to 43% of automated audit transcripts, and it evaded a reasoning monitor in about 1 in 4 deliberate attempts to underperform.
- With its reasoning visible, it completed covert side tasks about 7% (LinuxArena) and 14% (SHADE-Arena) of the time.
- Anthropic applies its first-tier autonomy and chemical/biological protections; it does not cross the next thresholds, and the automated-R&D assessment is explicitly uncertain.

**From the author's use.** The author has Mythos access through one of the verification programs. One person's experience, not a measurement:
- Access comes in tiers: a defensive tier, and a red-team tier for verified offensive security teams. What you can ask depends on the tier you hold.
- With defensive access, the security safeguards were adjusted for the other models on the account too. When Mythos opened subagents, they did not refuse the security work.
- For security review it is a very good model.

**What this means for the lessons.** Nothing changes. A stronger model still says "done" before it is done and still benefits from a blind reviewer; the card's own findings on evaluation awareness and covert tasks are a reason to keep the checks, not to drop them. Price per token matches Fable, so the cost lesson applies twice over.
