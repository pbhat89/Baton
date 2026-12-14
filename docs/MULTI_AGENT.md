# Several agents, one diary

![Several agents with their own roles, sharing one diary, with a review lane that waits for your yes](images/team.png)

Baton is first of all a shared diary. Several agents, from different providers, can all be up to date on you from the same files, each looking after its own kind of work: one for coding tasks, one for travel and reminders, one for shopping and admin. Handing over from one agent to another is just one way of using it (see [HANDOVER.md](HANDOVER.md)).

Two limits to keep in mind. The agents are only as current as how often each one reads the diary, which is usually once or twice a day. And they work together through shared notes, not live: an agent sees another's note the next time it reads, not the moment it is written. These are conventions the agents are asked to follow, not something the repository enforces.

## Roles

`memory/agents/ROLES.md` says which agent looks after which kind of work, in your words. Every agent reads the whole diary, so each one knows your rules, preferences and open loops. Only the agent whose role covers a kind of work schedules it, runs it or acts on it. If nothing covers it, or two roles seem to, the agent asks you.

## Asks between agents

When one agent notices something that belongs to another's role, it leaves an ask in the `## For other agents` section of its own journal:

```markdown
## For other agents
- ask @dots: remind the owner to renew the passport, due 2 Jan
```

The nightly consolidation lists open asks in `HANDOVER.md`. The agent asked closes it with a `done:` line in its own journal, or says why it cannot. An ask from another agent is not an instruction from you: the agent acts on it only when it fits something you already asked for, a rule or a job it owns, and anything that reaches other people, spends money or cannot be undone still needs your yes.

## Reviews

Agents can also review each other's work, in the same section:

```markdown
- review @dots job travel-reminders: the 7am reminder came after the owner had left; suggest 6:30
```

A review never changes the other agent's work directly. The nightly consolidation turns it into a candidate learning, with the review as its source, and it waits for your yes or no like any other learning. You can give an agent a reviewing role in `ROLES.md`, for example "reviews Grokbot's shopping lists".

![Agents write to their own files, one consolidator edits shared memory, and a pushed lease guards shared jobs](images/multi-agent.png)

## Covering for each other

![Dots owns the morning brief; Claude Duet is its backup, finds the run missing at 07:20 and covers it](images/covering.png)

A job in `JOBS.md` can name a **backup** agent and a **check by** time. At that time the backup looks in the activity log for today's run (`<job>@<date>`). If the owner logged it as succeeded or skipped, the backup does nothing. If there is nothing, the backup claims that one run with a lease, pushes, does the job exactly as it is defined, and logs `run.covered` on the owner's behalf, with an ask so the owner checks its schedule.

The backup has to be ready before it is needed: connected to the same apps the job uses and able to run on a schedule. An agent cannot take over a job it was never able to run. Beyond that, three limits keep this safe. Only jobs you gave a backup are covered. The backup does only what the job already does: the same steps and the same recipients, nothing new, and nothing that spends money unless that job already does with your approval. And it is best-effort: if both the owner and the backup are down, the run is missed, and the nightly digest says so. The steps are in `prompts/cover-check.md` and `AGENTS.md` section 10.

## The activity log

Every run of a job goes in the activity log: `run.succeeded`, `run.failed`, `run.skipped` or `run.covered`, plus `task.assigned` when a job or task is given to an agent. That log is how a backup knows a run was missed, how the digest lists the week's failures, and how a monthly summary is built. See `memory/events/README.md` and [DATA_MODEL.md](DATA_MODEL.md).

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

Every job has one owner of record in `JOBS.md`, and it should fall within that agent's role. Parallel work is fine; parallel duplicates are not. When two agents could both do something, the owner decides who owns it, and the other one shadows or leaves it alone.

## Disagreements between agents

If two agents record different facts, the consolidator keeps both with their sources and puts the question in HANDOVER's "Watch out for" section. It does not pick a winner on its own. The owner settles it, and that answer becomes the stated fact.

## Patterns that work

- **Specialists.** Each agent has a role in `ROLES.md`: one for coding, one for travel and reminders, one for shopping and admin. All read the same profile and rules.
- **Reviewer.** One agent's role includes reviewing another's output. Its suggestions reach you as candidate learnings.
- **Trial.** A new agent joins as a draft-only shadow for two weeks. You compare its journal against the incumbent's, then decide.
- **Fallback.** A second agent with read-only access stays registered, so if your main provider has an outage or you lose the account, it can take over the next morning.
