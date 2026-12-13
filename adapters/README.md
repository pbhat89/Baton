# Adapters

Provider notes for connecting an agent to your diary. Products change quickly, so each note says what was tested and what was not. If you get Baton working with another agent, a pull request with a new adapter note is the most useful contribution you can make.

Four separate capabilities matter, and an agent can have one without the others. Check each one yourself; a connection that works in a conversation may not work in a scheduled run.

| Agent | Read the private repo | Write to it | Scheduled runs can reach it | Fallback | Tested by the maintainer |
| --- | --- | --- | --- | --- | --- |
| [Claude](claude.md) | Yes, through its GitHub connection | Yes, in conversations and tasks | Not in my setup: a scheduled run signals a task that can | Paste mode | Yes, daily use, December 2026 |
| [ChatGPT](chatgpt.md) | Yes, through its GitHub connector | Depends on the connector and plan; check | Depends on plan; check | Paste mode | Yes, as the original agent, December 2026 |
| [Gemini](gemini.md) | Varies by product | Varies | Varies | Paste mode | No, help wanted |
| [Any other agent / paste mode](any-agent.md) | Through you | Through you | No | Not needed | Paste mode, yes |

"Tested" means I used it in my own setup on the date shown. Products, plans and permissions change often, so treat this table as a starting point, not a guarantee.

Every adapter follows the same shape: connect, prove a write with a test commit you can see on GitHub, paste `prompts/init.md` or `prompts/join.md`, then schedule the core jobs and verify the first scheduled run separately. Paste-mode agents rely on you to commit, so they never hold leases or own shared jobs.
