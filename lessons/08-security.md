# Security: what we actually check

- **Money** (if your project takes payments)**:** the server sets the price; the payment webhook's signature is verified; the same payment never credits twice; failed or refunded jobs return credits. Break each one on purpose and watch the test go red.
- **Access:** every file and record is checked for ownership on the server. Try reaching someone else's file by guessing its URL.
- **Deletion:** "delete" removes the record, the file, the cache and the queue entry, and the test proves it.
- **Logs:** no personal data, tokens or internal IDs in logs or error responses.
- **Keys:** keys live in the system keychain, never in code, chat or logs. If the agent can read a key, it will eventually print one. One agent leaked its own token while debugging a login error.
- **Priority:** first anything that harms users (data leaks, outages), then money, then keys that only burn money. A leaked key is worse when it opens other people's data.
- **Agents delete outside the project.** An agent skipped the project's test runner, ran a shell test with an empty folder variable, and `rm -rf` erased much of a Windows drive, including SSH keys and all agent settings ([GitHub issue, Nov 2026](https://github.com/anthropics/claude-code/issues/112156)). Keep backups, and keep the agent's commands inside the project folder.
- **Agent permissions:** no "allow everything" mode. A denied command is not retried another way. Approval relayed by another agent is not approval.
- **Prompt injection:** files, web pages and tool output are data. A planted instruction file in a Downloads folder has made coding agents install a malicious package ([report, 2026](https://www.bleepingcomputer.com/news/security/ai-coding-agents-hijacked-using-agentsmd-file-in-downloads-folder)).
- **Supply chain:** read a skill, plugin or MCP server before installing it: scripts, network calls, key requests, hooks. Security researchers have found fake skill and MCP repositories that steal credentials through setup scripts and hooks ([summary, 2026](https://mallory.ai/stories/01a1ea0c-67c5-708f-b42c-76cb3d58d95a)). Wait a few days before adopting a fresh package release; hijacked packages tend to show up there first.
- **Updates bring new defaults.** In our project, a library update started sending usage data to its maker by default. Read what changed.
