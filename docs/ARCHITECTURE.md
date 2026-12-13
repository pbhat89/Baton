# Architecture

![Baton architecture](images/architecture.png)

Baton separates four things that most agents keep mixed together.

## 1. Capture: what comes in

Four sources feed the diary:

- **Conversations** with the owner: preferences stated, decisions made, tasks asked for.
- **Connected apps**: calendar, mail, task trackers, code hosts. Agents record what matters about them (a commitment, a deadline), not their raw content.
- **Events**: a job ran, a task finished, a watch triggered, a connector broke.
- **Feedback**: corrections and reactions, in the owner's words.

## 2. Journal and event log: short-term, append only

Raw capture goes into files that belong to one agent each:

- `memory/journal/YYYY-MM-DD/<agent-id>.md`: one file per agent per day, written only by that agent, with a `## Feedback` section for the owner's corrections.
- `memory/events/YYYY-MM/<agent-id>.jsonl`: the activity log. One JSON line per event, one file per agent per month: what was assigned, what ran, what failed, what another agent covered. See [DATA_MODEL.md](DATA_MODEL.md) for how it grows and how to keep it small.

Because each agent appends only to its own files, two agents working at the same time rarely touch the same file. Rarely is not never: two sessions of one agent, or urgent edits to a shared file, can still collide, and the sync protocol's re-read and retry handles that.

## 3. Consolidation: from raw to durable

Once a day, a single agent holding the consolidation lease reads everything since its cursor and updates long-term memory with small edits. It is the only routine writer of shared files, which keeps conflicts rare. The idea is borrowed loosely from how people consolidate memories during sleep: capture all day, sort at night.

## 4. Long-term memory: curated, tagged, small

| Folder | Changes | Example |
| --- | --- | --- |
| `profile/` | Slowly | "Only message me when something needs me" [stated] |
| `world/` | Weekly | Project status, open loops, people and how they relate to the owner |
| `jobs/` | When jobs change | Who runs what, when, and in what state |
| `connectors/` | Rarely | Which agent has which app, for what |
| `learnings/` | Weekly | "Owner prefers aisle seats" candidate, from two bookings |

Every line carries a provenance tag: stated, inferred or verified, with a date and, for the last two, an agent.

## 5. The digest: HANDOVER.md

A single page, rewritten nightly, that any agent can read in seconds. It is the answer to "I am new here, what do I need to know?" Everything else is one link away.

## 6. Agents and their ledgers

`ROLES.md` says which agent looks after which kind of work; every agent reads everything and acts only within its role, leaving asks and reviews for the others in its journal (see [MULTI_AGENT.md](MULTI_AGENT.md)). Each agent also has a ledger: capabilities, jobs owned, jobs shadowed, and a catch-up cursor (the last commit from another agent it has fully read). The cursor is what makes catch-up cheap: an agent reads only what changed since then.

## Design choices and their trade-offs

- **Git over a database.** Every change is versioned, attributed and reversible, and any agent with GitHub access can use it. The cost is latency (minutes, not milliseconds) and no real-time locking. For a personal diary that is the right trade in my view; for agents that coordinate second by second, it is not.
- **Markdown over a schema.** Humans can read and fix it on a phone. The cost is looser structure; `baton.json`, `leases.json` and the event log are JSON where machines need precision.
- **One consolidator.** Simpler and far fewer conflicts, at the cost of a single point of failure. The lease expires, so another agent can take over if the owner agent goes quiet, and the morning job flags a digest that has not been refreshed for more than 36 hours.
- **Owner-gated learning.** Slower to adapt than an agent that rewrites its own instructions. The gate is an instruction in `AGENTS.md` that agents are asked to follow, not a technical control: nothing in a Git repository can authenticate who approved a learning. It narrows the risk of an agent being talked into a bad rule by an email it read; it does not remove it. Keep anything consequential (payments, sending in your name) behind your agent product's own approval settings, not behind this diary.
