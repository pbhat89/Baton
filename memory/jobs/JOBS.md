# Jobs

> Every scheduled or recurring job, whichever agent runs it. This file documents jobs; it does not run them.
> Status words: requested, configured, attempted, verified, paused, ended, superseded (see AGENTS.md).
> A job being shadowed has two rows: the original (owner of record) and the shadow, linked by `shadow_of`.
> `backup` is the agent that covers the job if a run is missed, and `check by` is when it looks (owner TZ). Leave both empty for a job nobody should cover. See AGENTS.md section 10.

| id | What it does | Owner agent | Cadence (owner TZ) | Status | Stop condition | Last verified run | shadow_of | backup | check by |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nightly-consolidation | Read all journals and events since last cursor, update memory, rewrite HANDOVER.md | | daily 22:00 | requested | never (core job) | | | | |
| morning-capture | Plan the day from calendar, open loops and jobs | | daily 07:00 | requested | owner turns it off | | | | |
| evening-capture | Log what happened today | | daily 21:00 | requested | owner turns it off | | | | |
| weekly-review | Turn feedback into candidate learnings, retire stale items | | weekly, Sunday 20:00 | requested | owner turns it off | | | | |
| cover-check | Look for missed runs of jobs this agent backs up, and cover them | | daily, at each job's check time | requested | owner turns it off | | | | |
