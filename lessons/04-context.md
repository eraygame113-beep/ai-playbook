# Context and the handoff file

- **Know the commands.** `/context` shows what fills the window, `/compact` summarises the conversation, `/clear` starts fresh, `/usage` shows how much of your limit is gone. Anthropic suggests watching `/usage` once long conversations become a noticeable share of it ([best practices](https://code.claude.com/docs/en/best-practices)).
- **Windows are large now; the risk is what gets lost.** Current models hold a very large context window and summarise on their own, so running out is rare. The signs that something got lost: the agent asks what you already answered, or quietly reverts a decision. The fix is a handoff file (below) and `/clear` when you switch tasks; a long, mixed conversation also gets worse answers than a fresh one.
- **Subagents are for independence, not for saving context.** Anthropic's guidance: handing a task to a subagent "doesn't make the answer any better", and context running out is rare. Use one when the reading is noisy (long logs, wide searches) or you need a reviewer who hasn't seen your reasoning.
- **Your old sessions are a source.** "Find the session where we fixed X" and "what did I like and dislike last time" work, and save re-explaining.
- **Keep the memory index small and let the agent decide what matters.** Claude's automatic memory loads only the first 200 lines of its index file ([docs](https://code.claude.com/docs/en/memory)). In Anthropic's own study, giving the agent a fixed rule such as "record only failures" lost much of the benefit of memory; letting it judge what is worth keeping worked better ([Anthropic, Nov 2026](https://www.anthropic.com/research/components-of-agent-memory)).

## The handoff file

A conversation is not memory. When it gets summarised, cleared or simply restarted the next day, the decisions that only lived in the chat are gone, and the agent asks again what you already answered. One file fixes most of this.

- **What goes in:** decisions already made (with the date and whose word it was), open requests, the next step, and where things are. Not a diary of what was done; that's what git history is for.
- **When to write it:** at the end of a block of work, before `/clear`, before leaving an agent alone overnight, and when you are near your usage limit. "Update the handoff, then I'll clear" becomes a habit within a day.
- **Replace, don't append.** Finished items leave the file; a newer decision replaces the older one on the same day. A handoff that only grows turns into the long diary nobody reads. Ours has a size limit that a hook enforces, so it cannot quietly grow.
- **Your words, dated.** "User, 28 Nov: no payments before launch" stops a later session from re-arguing a settled question, and shows which word is newest when two disagree.
- **A fresh session starts there.** "Read HANDOFF.md, then continue" is a complete first message. A fresh session that reads one good page usually beats an old one dragging a long history.
- **Why not just compact?** A summary keeps the rules file and drops decisions that only lived in the chat. After one, our agent asked a question we had already answered. The file doesn't forget.

A starting point:

```text
# Handoff (updated 28 Nov, 16:40)
Now: what is in progress, in one or two lines.
Next: the very next step.
Decided: user 27 Nov: ...; user 28 Nov: ...
Waiting on the user: ...
Where things are: the main files or links.
```
