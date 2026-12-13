# Nightly consolidation (scheduled, one agent only)

Only the agent named in `baton.json` under `consolidation.owner_agent` runs this, and only after its claim on the `nightly-consolidation` lease has been pushed successfully.

---

Follow `AGENTS.md`. Pull the diary.

1. **Claim the lease and publish the claim.** Run `python scripts/baton.py lease claim nightly-consolidation --agent <agent-id> --hours 2` (or edit `memory/jobs/leases.json` by hand), then commit and push straight away. If the push is rejected, pull, re-read `leases.json`, and stop if another agent now holds an unexpired lease. Do not start step 2 until your claim is on the remote.
2. **Find where to start.** Take your cursor from your ledger. If that commit no longer exists or your ledger has no cursor, fall back to the date of the last verified refresh in `memory/HANDOVER.md` and read every journal and event from that date. Note in your journal that you used the fallback.
3. **Read** every commit, journal file and event since then, from all agents. If you have already consolidated a note (the same text is already in long-term memory), skip it rather than adding it twice.
4. **Update long-term memory** with small, specific edits:
   - `feedback/feedback.md`: copy in each `## Feedback` line from the journals, with date and agent.
   - `profile/`: add stated preferences and rules, exactly as quoted. Never promote an inferred line.
   - `world/`: update projects and open loops; close finished loops.
   - `jobs/JOBS.md`: update each job's status word and last verified run, from the `run.*` lines in the activity log. Do not create or delete scheduler jobs here.
   - `connectors/CONNECTORS.md`: reflect connections added or removed.
   - `learnings/LEARNINGS.md`: add each new `review` line from the journals as a `candidate`, with the review as its source and the reviewing agent as proposer.
   - Remove anything the owner asked to forget, everywhere it appears.
5. **Merge duplicates** between agents' journals. Where two agents disagree on a fact, keep both with their sources and add the question to "Watch out for" in `HANDOVER.md`.
6. **Rewrite `memory/HANDOVER.md`** so it is true tonight, under about 600 words. List open asks under "Asks between agents" (who asked whom, what, since when) and drop the ones closed by a `done:` line. Set "Last verified refresh" to now, your agent-id and the newest commit you read. If any agent's journal is missing for a day it was expected to write, say so under "Watch out for". List the last seven days' `run.failed` and `run.covered` lines under "Watch out for" too, one line each.
7. **Check.** Run `python scripts/baton.py check` if you can, and fix anything it flags.
8. **Roll up a finished month.** On the first night of a month, write last month's `memory/events/YYYY-MM/SUMMARY.md` with `python scripts/baton.py rollup --month YYYY-MM`, or by hand in the same shape: runs per job and outcome, then each failure and cover in one line.
9. **Close.** Append a `run.succeeded` line for `nightly-consolidation@<date>` to your own event file, record the new cursor in your ledger, release the lease, commit and push. Only now count the backlog as cleared.
10. **If you run long:** renew the lease (claim again and push) before it expires.
11. Message the owner only if a job failed, a rule changed, or something needs a decision.
