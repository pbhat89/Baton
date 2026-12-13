# Adapters

Provider notes for connecting an agent to your diary. Products change quickly, so each note says what was tested and what was not. If you get Baton working with another agent, a pull request with a new adapter note is the most useful contribution you can make.

| Agent | GitHub read/write | Scheduling | Tested by the maintainer |
| --- | --- | --- | --- |
| [Claude](claude.md) | Yes, through the GitHub connection | Yes, where the product offers scheduled tasks | Yes, daily use |
| [ChatGPT](chatgpt.md) | Yes, through its GitHub connector (check your plan) | Yes, where the product offers scheduled tasks | Yes, as the original agent |
| [Gemini](gemini.md) | Varies by product | Varies | No, help wanted |
| [Any other agent / paste mode](any-agent.md) | Optional | Optional | Paste mode, yes |

Every adapter follows the same shape: connect, test with a harmless read, paste `prompts/init.md` or `prompts/join.md`, then schedule the core jobs if the agent supports it.
