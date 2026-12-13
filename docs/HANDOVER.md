# The handover protocol

![Handover timeline: leaving agent prepares, new agent joins and shadows, owner verifies and cuts over](images/handover.png)

Handover is one way to use a shared diary: one agent takes over another's role. It should feel like a well-run job handover: the person leaving writes things down, the person joining reads them and asks questions, and for a while both are around.

## Five stages

1. **Prepare.** The leaving agent runs `prompts/handover-out.md`: a full consolidation, exact state of every job, what each connection needs to be recreated, and notes to its successor. If the old agent is already gone (account lost, subscription ended), skip this; the diary as of the last consolidation is your handover.
2. **Join.** The new agent runs `prompts/join.md`, reads the diary and summarises what it understood. You correct it. Corrections go into feedback.
3. **Reconnect.** Connections do not transfer. The new agent lists what the old one had and you reconnect what you still want, through the new provider's own sign-in.
4. **Shadow, draft-only.** For each job it will take over, the new agent runs its own copy alongside the original and writes the output to its journal only. A shadow sends no messages, books nothing, publishes nothing and changes nothing outside the diary. The original stays live and stays the owner of record.
5. **Cut over.** Changing a line in `JOBS.md` does not stop or start anything; schedulers do. So cut over one job at a time, in this order:
   1. Compare the shadow's drafts with the original's results for a few runs.
   2. You approve the switch.
   3. Turn the original off in the old agent's scheduler, and check it is really gone.
   4. Turn the new job on in the new agent's scheduler (`configured`).
   5. Check the new job's first live run yourself, then mark it `verified` and make the new agent owner in `JOBS.md`. Mark the old row `superseded`.
   6. When every job has moved, mark the old agent `left`.

**Rolling back.** If the first live run goes wrong, turn the old job back on, mark the new one `paused` with a note, and try again later. The old job's definition is still in `JOBS.md`, so nothing is lost.

**If the old account is already gone.** You cannot turn off its scheduler, and you cannot ask it to prepare. Revoke its access to the repository from GitHub's side (remove the app or connector in your GitHub settings) so it cannot write any more. Expect that its reminders might still reach you for a while if its provider keeps running them. Then go straight to join, reconnect and cut over, using the diary as it stood at the last verified refresh.

## What carries over and what does not

| Carries over | Does not |
| --- | --- |
| Preferences, rules, learnings | Credentials and connector sign-ins |
| Projects, people, open loops | Running scheduled jobs |
| Job definitions and their history | The old agent's private memory and chat history |
| Feedback in your words | Anything never written to the diary |

That last row is the real lesson. The diary is only as good as the nightly consolidation that fills it. An agent that keeps everything in its own memory and writes nothing down leaves nothing behind.
