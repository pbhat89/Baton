# Running several agents on one diary

![Several agents sharing one diary through their own lanes, a lease for shared jobs and a pull, read, write, push cycle](images/multi-agent.png)

You may want more than one agent for a while: one is better at research, another at your calendar, a third you are just trying out. Baton lets them share one memory without stepping on each other.

## Lanes

Each agent writes freely only in its own lanes: its journal file for the day and its ledger. The event log and feedback file are append-only and shared. Everything else is shared memory, edited routinely by the consolidation owner and otherwise only for small, urgent corrections.

## The sync protocol

1. Pull.
2. Read what changed since your cursor.
3. Write in your lane; make shared edits small.
4. Commit with your agent-id as the prefix.
5. Push. If rejected, pull, re-apply the small change to the new version, push again. Never force-push.
6. Move your cursor.

## Leases for shared jobs

Some jobs must run once, not once per agent: nightly consolidation, a daily briefing, a price watch. Before running one, an agent claims a lease in `memory/jobs/leases.json`:

```json
{"job": "nightly-consolidation", "agent": "claude", "claimed": "2026-12-13T22:00:00+08:00", "until": "2026-12-14T00:00:00+08:00"}
```

If another agent holds an unexpired lease, it does not run. Leases expire so a stalled agent cannot block the job for ever. `python scripts/baton.py lease claim|release` does this for agents that can run scripts.

Git is not a lock server, so two agents could in theory claim within seconds of each other. The push that lands second is rejected, re-reads the lease file, sees the other claim and stands down. For a job that runs once a night, that is enough.

## Ownership

Every job has one owner of record in `JOBS.md`. Parallel work is fine; parallel duplicates are not. When two agents could both do something, the owner decides who owns it, and the other one shadows or leaves it alone.

## Disagreements between agents

If two agents record different facts, the consolidator keeps both with their sources and puts the question in HANDOVER's "Watch out for" section. It does not pick a winner on its own. The owner settles it, and that answer becomes the stated fact.

## Patterns that work

- **Specialists.** One agent owns calendar and travel, another owns research and writing. Both read the same profile and rules.
- **Trial.** A new agent joins as a shadow for two weeks. You compare its journal against the incumbent's, then decide.
- **Fallback.** A second agent with read-only access stays registered, so if your main provider has an outage or you lose the account, it can take over the next morning.
