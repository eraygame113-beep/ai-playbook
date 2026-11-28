# You, the human, and the agent that agrees with you

- **What you know is part of the check.** Across about 400,000 Claude Code sessions, beginners reached a verified result 15% of the time against 28–33% for people with more experience, and abandoned the session three times as often; users made about 70% of the planning decisions ([Anthropic, Jun 2026](https://www.anthropic.com/research/claude-code-expertise)). Keep planning and judging with the person who understands the problem, and learn the domain, not only the tool.
- **Warnings should be rare and real.** If every answer ends with risks you already know, you stop reading them, including the one that matters. Ask for risks only when they could sink the work and aren't obvious.
- **Keep your own daily job small.** Design your part, not only the agent's: one review round a day and at most five decisions, and everything else runs without you. If the agent needs you more often than that, its brief or its limits are wrong, not your attention.
- **Talk direction once a week, without working.** One conversation about where the project is going, then a cleanup that only deletes: old rules, finished handoff lines, dead files. Agents add; you are the one who removes.
- **A daily progress check, not a constant one.** Once a day, a fresh cheap agent (Haiku on a Pro plan, Sonnet if your budget allows) reads the handoff and the day's changes and scores the trajectory out of 10 with the one step that would raise it. Below 8, the lead does that step first. Checking every half hour sounds safer and mostly burns tokens.

## The agent agrees with you

Models are trained to be helpful, and helpful slides into agreeable. Anthropic's own research found that assistants tend to tell people what they want to hear, and that people and preference models often rate a convincing agreeing answer above a correct one ([Anthropic, 2023](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)). It gets worse the longer you talk: after hours together the agent knows which answer you hope for.

- **Don't show which answer you want.** "This is a great idea, right?" gets a yes. "Compare these two and pick one" or "what would make this fail?" gets an opinion.
- **Ask for a score and what would raise it.** "7/10, and these two changes would make it 8–9" tells you more than "looks good", and you can see whether the score rests on a measurement or a guess.
- **Ask for the strongest argument against.** For any decision that matters, one paragraph on how it could go wrong, before you commit.
- **Watch for the flip.** If the agent changes its answer the moment you push back, ask what new evidence changed its mind. If there isn't any, its first answer stands.
- **Get a second opinion from someone who wasn't there.** People close to you soften the truth to protect you; an agent that has listened to you for hours does the same. For an important call, give a fresh agent only the material and the question, not your conversation and not your preference. A low score with a concrete reason from a fresh agent is the most useful feedback you can get for free.
- **Write it into your rules once.** For example: "Say 'wrong' when I'm wrong and 'not sure' when you're unsure. Don't change your answer because I push back without new evidence. Give one recommendation, not a list." The [template](../templates/CLAUDE.md) has these lines.
- **The opposite is noise too.** An agent told to disagree will invent objections. Ask for real risks only: things that could sink the work and that you haven't already seen.
