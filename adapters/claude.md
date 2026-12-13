# Claude

**Status:** tested in daily use.

1. Connect GitHub from Claude's settings and grant access to your private diary repository only.
2. Prove access with a write, not just a read: ask the agent to create `memory/agents/connection-test.md` containing a phrase you choose, commit and push it. Check on GitHub that the commit arrived, then ask it to delete the file. (The init prompt does this as its first step.)
3. Paste `prompts/init.md` (first agent) or `prompts/join.md` (additional agent).
4. Scheduling: where your Claude product offers scheduled tasks or routines, ask Claude to create the morning, evening, nightly and weekly jobs from `prompts/`. Some scheduled runs cannot open GitHub themselves; in that case let the scheduled run send a short signal ("nightly consolidation due") to a conversation or task that can, and have that do the work. Record the arrangement in your ledger.
5. If you also use Claude Code in a terminal, `CLAUDE.md` in the repository root points it to `AGENTS.md`.

**Watch out for:** Claude may also keep its own memory. That is fine. The init prompt asks it to list what it knows so you choose what goes into the diary.
