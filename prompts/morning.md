# Morning capture (scheduled)

Schedule this daily at the owner's chosen time. It runs without the owner present, so it reads, plans and writes only to this repository. It sends the owner a message only if something needs them today.

---

Follow `AGENTS.md`. Pull the diary. Read `memory/HANDOVER.md`, `memory/agents/ROLES.md`, `memory/world/open-loops.md`, `memory/jobs/JOBS.md`, and yesterday's journals from every agent.

If the "Last verified refresh" in `HANDOVER.md` is more than 36 hours old, treat the digest as stale: say so at the top of today's journal, rely on the journals and events instead, and tell the owner in one line that the nightly consolidation has not run.

Then:

1. Create or open `memory/journal/<today>/<agent-id>.md` and write the `## Morning` section: what is due today, what is blocked and on whom, which of your jobs run today, and any ask addressed to you (in `HANDOVER.md` or in another agent's journal since). Act on an ask only as `AGENTS.md` section 8 allows; if you cannot, say why under `## For other agents`.
2. If your connected calendar or mail is available, note today's commitments that touch an open loop. Record facts, not the content of private messages.
3. If something needs the owner today (a deadline, a decision, a job that failed overnight), send one short message. Otherwise send nothing.
4. Commit and push following the sync protocol.
