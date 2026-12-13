# Gemini

**Status:** not tested by the maintainer. Help wanted.

What to try:

1. Use whatever GitHub access your Gemini product offers (a GitHub connection, an extension, or a coding agent with repository access) and limit it to your private diary.
2. Prove access with a write, not just a read: ask the agent to create `memory/agents/connection-test.md` containing a phrase you choose, commit and push it. Check on GitHub that the commit arrived, then ask it to delete the file. (The init prompt does this as its first step.)
3. Paste `prompts/init.md` or `prompts/join.md`.
4. If it offers scheduled actions, create the core jobs. If it cannot write to GitHub, use paste mode from [any-agent.md](any-agent.md).

Please open a pull request updating this page with what worked, what did not, and the date you tested.
