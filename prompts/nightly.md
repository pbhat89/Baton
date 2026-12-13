# Nightly consolidation (scheduled, one agent only)

Only the agent named in `baton.json` under `consolidation.owner_agent` runs this, and only after claiming the `nightly-consolidation` lease.

---

Follow `AGENTS.md`. Pull the diary.

1. Claim the lease: `python scripts/baton.py lease claim nightly-consolidation --agent <agent-id> --hours 2`, or edit `memory/jobs/leases.json` by hand. If another agent holds an unexpired lease, stop.
2. Find your cursor in your ledger. Read every commit, journal file and event since then, from all agents.
3. Update long-term memory with small, specific edits:
   - `profile/`: add stated preferences and rules, exactly as quoted. Never promote an inferred line.
   - `world/`: update projects and open loops; close finished loops.
   - `jobs/JOBS.md`: update each job's status word and last verified run. Do not create or delete scheduler jobs here.
   - `connectors/CONNECTORS.md`: reflect connections added or removed.
   - Remove anything the owner asked to forget, everywhere it appears.
4. Merge duplicates between agents' journals. Where two agents disagree on a fact, keep both with their sources and add the question to "Watch out for" in HANDOVER.md.
5. Rewrite `memory/HANDOVER.md` so it is true tonight, under about 600 words.
6. Run `python scripts/baton.py check` if you can, and fix anything it flags.
7. Append a `job.run` event, record the new cursor in your ledger, release the lease, commit and push.
8. Message the owner only if a job failed, a rule changed, or something needs a decision.
