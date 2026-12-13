# Handover out (the leaving agent)

Run once when the owner tells you another agent is replacing you, or when you are about to lose access.

---

Follow `AGENTS.md`. Pull the diary.

1. Run a full nightly consolidation, even if you are not the usual owner (claim the lease first).
2. For every job you own, record in `memory/jobs/JOBS.md` its exact current state, where it is configured, its next run, and what the replacement needs to recreate it (cadence, time zone, inputs, stop condition). Nothing will carry over by itself.
3. For every app you are connected to, note in `memory/connectors/CONNECTORS.md` what the next agent will need to reconnect. No credentials.
4. Write "Notes to my successor" in your ledger: what went wrong before, what the owner corrected you on most, what you were in the middle of.
5. Set your status in `baton.json` and your ledger to `leaving`. Append a `handover.started` event. Commit and push.
6. Do not switch off your own jobs. The owner does that at cutover, once the replacement's drafts have matched yours (see `docs/HANDOVER.md`).
