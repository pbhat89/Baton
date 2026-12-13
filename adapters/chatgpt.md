# ChatGPT

**Status:** tested as the original agent behind the design. Features vary by plan and change often; check what yours includes.

1. Connect GitHub through ChatGPT's connectors or apps settings and grant access to your private diary repository only.
2. Prove access with a write, not just a read: ask the agent to create `memory/agents/connection-test.md` containing a phrase you choose, commit and push it. Check on GitHub that the commit arrived, then ask it to delete the file. (The init prompt does this as its first step.)
3. Paste `prompts/init.md` or `prompts/join.md`.
4. Scheduling: where your plan offers scheduled tasks, create the four core jobs from `prompts/`. Confirm each one appears in the scheduler before you count it as configured.
5. If the connector can read but not write in your setup, use paste mode from [any-agent.md](any-agent.md) for writes.

**Watch out for:** connectors and schedulers are separate from conversations. A job promised in chat is not a job until it shows in the scheduler. Ask the agent to record the status word honestly in `JOBS.md`.
