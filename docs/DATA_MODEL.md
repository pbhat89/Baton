# What the diary stores, and how it grows

![The files in a Baton diary, grouped by how fast they grow](images/data-model.png)

Baton has no database. Each "table" below is a plain file or folder, and Git is the history. That keeps it readable by any agent and by you.

| Entity | Where | One row is | Grows |
| --- | --- | --- | --- |
| Agent | `memory/agents/<id>.md`, `baton.json` | an agent, its provider, status and cursor | with each agent you add |
| Role | `memory/agents/ROLES.md` | what one agent looks after, reviews and covers | slowly |
| Job | `memory/jobs/JOBS.md` | a job, its owner, backup, cadence, status and stop condition | slowly |
| Lease | `memory/jobs/leases.json` | a claim on a job or a single run, with an expiry | stays small; expired claims are dropped |
| Rule, preference | `memory/profile/` | something you said, in your words | slowly |
| Learning | `memory/learnings/LEARNINGS.md` | a lesson with its source and status | a few a month |
| Connector | `memory/connectors/CONNECTORS.md` | an app, which agent uses it, for what | slowly |
| Run and other events | `memory/events/YYYY-MM/<agent>.jsonl` | one thing that happened: assigned, succeeded, failed, skipped, covered, and so on | every day |
| Journal entry | `memory/journal/YYYY-MM-DD/<agent>.md` | one agent's day: morning, evening, feedback, asks and reviews | every day |
| Feedback | `memory/feedback/feedback.md` | one correction, dated, in your words | most weeks |
| Monthly summary | `memory/events/YYYY-MM/SUMMARY.md` | runs per job and outcome for a month, then each failure and cover | once a month |
| Digest | `memory/HANDOVER.md` | the one page every agent reads first | fixed size, rewritten nightly |

The key that joins most of it is the **job id**. A job in `JOBS.md` has many runs in the activity log. Each run is named `<job>@<date>`, so the owner, its backup and the nightly consolidation all describe the same run the same way.

## How big does it get?

A rough guide, with three agents each writing a journal a day and about five log lines a day each:

- Activity log: about 5,500 lines a year, around 1 MB.
- Journals: about 1,100 small files a year, a few MB.
- Everything else stays small, because consolidation keeps it curated.

Git handles that comfortably for years. The bigger risk is not size but agents reading too much, so the read order in `AGENTS.md` keeps them to the digest, their own cursor and the last 30 days.

## Managing growth

1. **Read recent, not everything.** Agents read the digest and what changed since their cursor. Nothing needs the whole history on a normal day.
2. **Roll up each month.** On the first night of a month the consolidating agent writes `SUMMARY.md` for the month just finished (`python scripts/baton.py rollup --month YYYY-MM`). Older questions like "how often did the morning brief fail in March?" are answered from the summary.
3. **Archive after a year.** Move journal and event folders older than 12 months to `memory/archive/`. Git keeps every version, so nothing is lost, and the working tree stays small. Do this by hand once a year, or ask your consolidating agent to propose it.
4. **Forget means forget.** When you ask an agent to forget something, it is removed from current files. It still exists in Git history and in any copies already sent to a provider. See `PRIVACY.md` for what that means in practice.
5. **If it ever outgrows files,** build a local index (for example SQLite) from the files for searching. Treat the index as disposable and the files as the truth, so any agent can still read the diary without it.
