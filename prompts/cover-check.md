# Cover check (scheduled, backup agents only)

Run this at the `check by` time of each job in `memory/jobs/JOBS.md` that names you as `backup`. Most days it finds the run done and writes nothing.

---

Follow `AGENTS.md`, section 10. Pull the diary.

1. **Which jobs.** List the jobs where `backup` is your agent id and `check by` has passed today (owner's time zone). Skip jobs that are paused, ended or superseded.
2. **Was it done?** For each, look in this month's activity log, from every agent, for a `run.succeeded`, `run.skipped` or `run.covered` line with `run` set to `<job>@<today>`. If there is one, move on. Do not write anything.
3. **Claim the run.** If there is none, run `python scripts/baton.py lease claim <job>@<today> --agent <your-id> --hours 1`, commit and push straight away. If the push is rejected, pull, and stop if someone else now holds that run.
4. **Look once more.** After the pull, check the activity log again. If the owner logged the run in the meantime, release your claim and stop.
5. **Do the job** exactly as `JOBS.md` and the owner's earlier instructions describe it. Use only the connections you already have. Send only what the job always sends, to the people it always sends to. Do not add steps, spend money or do anything that cannot be undone unless the owner already approved that job doing it. If you cannot do part of it, do the rest and say what you left out.
6. **Record it.** Append to your own event file:
   `{"ts": "...", "agent": "<your-id>", "type": "run.covered", "ref": "<job>", "run": "<job>@<today>", "on_behalf_of": "<owner agent>", "status": "verified", "summary": "<what you did, what you left out>"}`
   In your journal's `## For other agents`, write `ask @<owner agent>: your <job> run on <today> was missed and I covered it; please check your schedule`.
7. **If you could not cover it,** append `run.failed` for the run with the reason, and tell the owner in one line. A missed run they were counting on is a blocker.
8. Release the lease, commit and push.
