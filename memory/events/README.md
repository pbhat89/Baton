# Events

Append-only, one JSON object per line. One folder per month and one file per agent, so agents never append to the same file: `events/2026-12/claude.jsonl`.

```json
{"ts": "2026-12-13T22:05:00+08:00", "agent": "claude", "type": "job.run", "ref": "nightly-consolidation", "status": "verified", "summary": "Consolidated 2 journals, 5 events; HANDOVER.md rewritten"}
```

Types in use: `job.run`, `job.created`, `job.ended`, `task.done`, `task.dropped`, `rule.added`, `rule.removed`, `learning.proposed`, `learning.confirmed`, `connector.added`, `connector.removed`, `agent.joined`, `agent.left`, `handover.started`, `handover.completed`, `forget.requested`.

Never edit or delete a past line, with one exception: when the owner asks to forget something, remove every line that holds it and append a `forget.requested` event that does not repeat the forgotten content.
