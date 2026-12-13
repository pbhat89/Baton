# Evening capture (scheduled, or at the end of a working session)

---

Follow `AGENTS.md`. Pull the diary. Open `memory/journal/<today>/<agent-id>.md` and write the `## Evening` section:

1. What happened today that is worth remembering: decisions the owner made, tasks finished or dropped, jobs that ran and their status word.
2. New preferences or rules the owner stated, quoted, with `[stated <date>]`. Do not edit profile files here; the nightly consolidation does that.
3. Feedback the owner gave you, under a `## Feedback` heading in this same file, in their words but trimmed to the instruction itself, with no other people's details. The nightly consolidation copies it into `memory/feedback/feedback.md`.
4. Anything you inferred about how the owner works, marked `[inferred <date> <agent-id>]`, as a question for later rather than a fact.
5. What is still open and what it waits on.
6. Under `## For other agents`: an ask for anything that belongs to another agent's role (`ask @<agent-id>: ...`), a review if you noticed something another agent could do better (`review @<agent-id> <job>: ...`), and a `done:` line for any ask you finished. See `AGENTS.md` section 8.

Append one event per notable item to your own event file, `memory/events/<yyyy-mm>/<agent-id>.jsonl`. Commit and push. Send no message.
