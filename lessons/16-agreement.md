# The agent agrees with you

Models are trained to be helpful, and helpful slides into agreeable. Anthropic's own research found that assistants tend to tell people what they want to hear, and that people and preference models often rate a convincing agreeing answer above a correct one ([Anthropic, 2023](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)). It gets worse the longer you talk: after hours together the agent knows which answer you hope for.

- **Don't show which answer you want.** "This is a great idea, right?" gets a yes. "Compare these two and pick one" or "what would make this fail?" gets an opinion.
- **Ask for a score and what would raise it.** "7/10, and these two changes would make it 8–9" tells you more than "looks good", and you can see whether the score rests on a measurement or a guess.
- **Ask for the strongest argument against.** For any decision that matters, one paragraph on how it could go wrong, before you commit.
- **Watch for the flip.** If the agent changes its answer the moment you push back, ask what new evidence changed its mind. If there isn't any, its first answer stands.
- **Get a second opinion from someone who wasn't there.** People close to you soften the truth to protect you; an agent that has listened to you for hours does the same. For an important call, give a fresh agent only the material and the question, not your conversation and not your preference. A low score with a concrete reason from a fresh agent is the most useful feedback you can get for free.
- **Write it into your rules once.** For example: "Say 'wrong' when I'm wrong and 'not sure' when you're unsure. Don't change your answer because I push back without new evidence. Give one recommendation, not a list." The [template](../templates/CLAUDE.md) has these lines.
- **The opposite is noise too.** An agent told to disagree will invent objections. Ask for real risks only: things that could sink the work and that you haven't already seen.
