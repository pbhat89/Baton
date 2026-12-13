# Activity log

Every agent appends what it did here: one JSON object per line, one folder per month and one file per agent, so agents never append to the same file: `events/2026-12/claude.jsonl`.

This is the record of what was assigned, what ran, what failed and what another agent covered. The nightly consolidation reads it, and the digest shows the last few failures and covers.

## Runs of a job

```json
{"ts": "2026-12-14T07:02:00+08:00", "agent": "dots", "type": "run.failed", "ref": "morning-brief", "run": "morning-brief@2026-12-14", "status": "attempted", "summary": "Audio step timed out; nothing sent"}
{"ts": "2026-12-14T07:24:00+08:00", "agent": "claude", "type": "run.covered", "ref": "morning-brief", "run": "morning-brief@2026-12-14", "on_behalf_of": "dots", "status": "verified", "summary": "Sent the written brief; audio skipped"}
```

| type | When to write it |
| --- | --- |
| `task.assigned` | A job or task was given to an agent. Add `"to"` and `"by"` (the owner, or the agent writing down what the owner said). |
| `run.succeeded` | A scheduled run finished and you checked its result. |
| `run.failed` | A run started and did not finish, or finished wrong. Say what failed in `summary`. |
| `run.skipped` | A run did not happen on purpose (paused, a holiday, nothing to do). Say why. |
| `run.covered` | You ran another agent's job because its run was missed. Add `"on_behalf_of"`. |

`ref` is the job id from `JOBS.md`. `run` is `<job id>@<date in the owner's time zone>`, so two agents describe the same run the same way. `job.run` with a `status` field is the older form of a run line; it is still read.

## Other events

`job.created`, `job.ended`, `task.done`, `task.dropped`, `rule.added`, `rule.removed`, `learning.proposed`, `learning.confirmed`, `connector.added`, `connector.removed`, `agent.joined`, `agent.left`, `handover.started`, `handover.completed`, `forget.requested`.

## Keeping it small

- Never edit or delete a past line, with one exception: when the owner asks to forget something, remove every line that holds it and append a `forget.requested` event that does not repeat the forgotten content.
- Read the last 30 days, not everything. Older months are summed up in each month's `SUMMARY.md`, written by `python scripts/baton.py rollup --month YYYY-MM` or by the nightly consolidation on the first night of a new month.
- After 12 months, move a month's folder to `memory/archive/events/`. Git keeps all history either way. See `docs/DATA_MODEL.md`.
