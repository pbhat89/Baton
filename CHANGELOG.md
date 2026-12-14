# Changelog

## Unreleased

- The several-agents figure (team.png) now shows four example agents, Claude Duet, Dots, Grokbot and Muse, each with its product icon (icons in docs/images/src/logos, owned by their makers), and Muse joining on trial as a draft-only shadow. The article text matches.
- README and article now say plainly why owning the memory matters (outages, account changes and weak export between assistants), that Baton is a pattern and not a product, and that covering works only if the backup agent is set up ahead of time.
- The article is now about half as long (about 1,750 words, five figures). Setup steps and detail live in the docs it links to. Figures renumbered to match.

## 0.4.0 (2026-12-13)

Agents can now cover for each other, and every run is logged.

- **Covering.** `JOBS.md` gains `backup` and `check by` columns. A new `prompts/cover-check.md` has the backup look for today's run (`<job>@<date>`) at the check time and, if it is missing, claim that run, do it exactly as defined and log `run.covered`. New `AGENTS.md` section 10 (later sections renumbered). `ROLES.md` gains a "Covers for" column.
- **Activity log.** `memory/events/` is now described as the activity log, with `task.assigned`, `run.succeeded`, `run.failed`, `run.skipped` and `run.covered`. `job.run` is still read.
- **Data model and growth.** New `docs/DATA_MODEL.md` and diagram: what is stored where, how fast it grows, monthly roll-ups, yearly archiving.
- `baton.py rollup --month YYYY-MM` writes a monthly `SUMMARY.md`. `check` validates run lines and warns on a backup without a check time; `status` shows backups. Thirteen tests.
- All diagrams redrawn in a new editorial style, plus two new ones: covering and the data model.
- The example diary has a backup, a failed run and a covered run.

## 0.3.0 (2026-12-13)

Baton is now framed as a shared diary that several agents work from at once. Handover is one way of using it.

- **Roles.** New `memory/agents/ROLES.md` says which agent looks after which kind of work. Every agent reads everything and acts only within its role. `init` and `join` add the agent's role, in the owner's words.
- **Asks between agents.** A new `## For other agents` section in each journal carries `ask`, `review` and `done` lines. The nightly consolidation lists open asks in `HANDOVER.md`. An ask from another agent is never treated as an instruction from the owner.
- **Review lane.** A review becomes a candidate learning with the review as its source, and waits for the owner's yes like any other.
- `HANDOVER.md` gains "Who looks after what" and "Asks between agents". `AGENTS.md` gains section 8, "Roles, asks and reviews" (later sections renumbered).
- `baton.py check` warns when `ROLES.md` names an unregistered agent; `status` lists roles; `new-day` creates all four journal sections. Ten tests.
- The example diary has roles, a review that became learning L3, and an open ask.
- New diagram, `team.png`; the cover now says "shared diary".

## 0.2.0 (2026-12-13)

Changes after an outside review of 0.1.0.

- **Events and feedback are now per agent.** Events go to `memory/events/YYYY-MM/<agent-id>.jsonl`; feedback goes into each journal's `## Feedback` section and the consolidating agent copies it into `feedback/feedback.md`. No agent appends to a file another agent appends to.
- **Leases count only once pushed.** `AGENTS.md`, `docs/MULTI_AGENT.md` and `prompts/nightly.md` now require the claim to be committed and pushed before work starts, describe renewal and expiry, and call leases best-effort coordination rather than a lock.
- **Shadowing is draft-only**, and `docs/HANDOVER.md` has a step-by-step cutover, a rollback, and what to do when the old account is already gone.
- **Learning outcomes are explicit:** yes confirms, no retires, no answer expires after being asked twice. Agents never retire a confirmed learning or a rule without asking.
- **Honest about enforcement.** `AGENTS.md`, the README and the docs now say plainly that the rules are instructions agents follow, not controls the repository enforces.
- **Setup proves writes.** The init prompt starts with a test commit you check on GitHub, and scheduled jobs stay `configured` until you have seen a scheduled run's commit.
- **Stale digest handling.** `HANDOVER.md` records the last verified refresh; the morning job flags a digest older than 36 hours; the nightly job has a fallback when the cursor is missing.
- **Privacy:** what a private repository does and does not protect, start-small advice, and rotate a leaked credential before rewriting history.
- **Adapters:** a capability table (read, write, scheduled access, fallback) with test dates.
- **`baton.py status`** now lists job owners from `JOBS.md` and hides expired leases; `lease claim` says plainly that the claim is local until pushed. The checker validates the new event layout. Nine tests.
- Diagrams redrawn to match.

## 0.1.0 (2026-12-13)

First public version.

- `AGENTS.md` operating manual: read order, write lanes, sync protocol, status vocabulary, provenance tags, owner-gated rules, job ownership and leases.
- Memory layout: handover digest, profile, world, jobs, connectors, journal, events, feedback, learnings, agent ledgers.
- Prompts: init, join, morning, evening, nightly, weekly, handover-out.
- Adapter notes for Claude, ChatGPT, Gemini (untested) and paste mode.
- `scripts/baton.py`: check, status, new-day, lease. GitHub Action running `check`.
- Fictional example diary for "Alex".
- The article behind the design, with a setup walkthrough, in `docs/article/`.
