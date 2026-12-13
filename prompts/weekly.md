# Weekly review: the self-learning loop

Run once a week by the consolidation owner. This is where feedback becomes learning, with the owner deciding. It is a review an agent runs from this prompt, not model training: nothing changes in any model, only in these files.

---

Follow `AGENTS.md`. Pull the diary. Read the last seven days of `memory/feedback/feedback.md`, journals and events.

1. Include the reviews agents left for each other this week. Look for patterns: the same correction twice, a job that keeps failing, a preference the owner keeps restating, a task type that always needs the same follow-up.
2. For each pattern, add a `candidate` row to `memory/learnings/LEARNINGS.md` with its sources. No source, no candidate.
3. Look at last week's candidates that got no answer. Ask about each one once more this week; if it was already asked twice, mark it `expired`. An expired learning is never acted on.
4. If the last week seems to contradict a confirmed learning or a rule, do not change it. Add it as a question for the owner instead.
5. Prepare a short message for the owner with at most three questions, each answerable with yes or no, for example: "You moved three meetings off Friday afternoons. Should I keep them clear from now on?" Send it only if there is at least one question.
6. When the owner answers:
   - yes: mark the learning `confirmed`, with the date and where they said it;
   - no: mark it `retired`, with the date;
   - if they state it as a standing rule, add it to `memory/profile/rules.md` in their words, tagged `[stated <date>]`.
7. Check `memory/jobs/JOBS.md` for jobs past their stop condition and propose ending them.
8. Commit and push.
