# Context is your scarcest resource

- **Know the commands.** `/context` shows what fills the window, `/compact` summarises the conversation, `/clear` starts fresh, `/init` drafts a CLAUDE.md.
- **Windows are large now; the risk is what gets lost.** Current models hold a very large context window, the amount of conversation the agent can keep in view (check your plan), and summarise on their own, so running out is rare. But a summary keeps CLAUDE.md and drops decisions that only lived in the chat: after one, our agent asked a question we had already answered. Put decisions in a file (the handoff file), then `/clear` when you switch tasks. A long, mixed conversation also gets worse answers than a fresh one.
- **Keep the main session thin.** It talks, decides and checks; subagents do the reading and return a short summary with file paths, not raw dumps.
- **Read big files in slices.** Logs with `tail` or `grep`, large files with offsets.
- **Your old sessions are a source.** "Find the session where we fixed X" and "what did I like and dislike last time" work, and save re-explaining.
