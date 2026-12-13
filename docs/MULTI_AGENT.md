# Running several agents on one diary

![Several agents sharing one diary through their own lanes, a lease for shared jobs and a pull, read, write, push cycle](images/multi-agent.png)

You may want more than one agent for a while: one is better at research, another at your calendar, a third you are just trying out. Baton gives them conventions for sharing one memory with as few collisions as possible. These are conventions the agents are asked to follow, not something the repository enforces.

## Lanes

Each agent writes freely only in its own lanes: its journal file for the day (feedback included), its own monthly event file and its ledger. Everything else is shared memory, edited routinely by the consolidation owner and otherwise only for small, urgent corrections.

Separate files make conflicts rare, not impossible. Two sessions of the same agent can still touch the same journal, and two agents making urgent edits to one shared file can still collide. On a rejected push, re-read the file as it is now and check your entry is not already there before adding it. If a provider runs several sessions of one agent at once, give each its own agent-id.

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

A claim counts only once it has been **committed and pushed**. Editing the file locally tells nobody anything. So the order is:

1. Pull, and check `leases.json` for an unexpired lease on the job. If one exists, stop.
2. Add your lease (by hand, or `python scripts/baton.py lease claim JOB --agent ID`), commit and push.
3. If the push is rejected, another agent wrote first. Pull, re-read `leases.json`, and stop if they now hold the job.
4. Do the work. If it may outlast the lease, renew it (claim again and push) before it expires.
5. Release, commit and push.

Leases expire so a stalled agent cannot block a job for ever; after expiry the next agent may claim it and starts from its own cursor. This is best-effort coordination on top of Git, not a lock. It makes double runs rare for jobs that run once a day or less. It does not guarantee a job runs exactly once, and it is the wrong tool for agents that must coordinate second by second.

## Ownership

Every job has one owner of record in `JOBS.md`. Parallel work is fine; parallel duplicates are not. When two agents could both do something, the owner decides who owns it, and the other one shadows or leaves it alone.

## Disagreements between agents

If two agents record different facts, the consolidator keeps both with their sources and puts the question in HANDOVER's "Watch out for" section. It does not pick a winner on its own. The owner settles it, and that answer becomes the stated fact.

## Patterns that work

- **Specialists.** One agent owns calendar and travel, another owns research and writing. Both read the same profile and rules.
- **Trial.** A new agent joins as a draft-only shadow for two weeks. You compare its journal against the incumbent's, then decide.
- **Fallback.** A second agent with read-only access stays registered, so if your main provider has an outage or you lose the account, it can take over the next morning.
