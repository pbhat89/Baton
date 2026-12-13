# The handover protocol

![Handover timeline: leaving agent prepares, new agent joins and shadows, owner verifies and cuts over](images/handover.png)

Changing agents should feel like a well-run job handover: the person leaving writes things down, the person joining reads them and asks questions, and for a while both are around.

## Five stages

1. **Prepare.** The leaving agent runs `prompts/handover-out.md`: a full consolidation, exact state of every job, what each connection needs to be recreated, and notes to its successor. If the old agent is already gone (account lost, subscription ended), skip this; the diary as of the last consolidation is your handover.
2. **Join.** The new agent runs `prompts/join.md`, reads the diary and summarises what it understood. You correct it. Corrections go into feedback.
3. **Reconnect.** Connections do not transfer. The new agent lists what the old one had and you reconnect what you still want, through the new provider's own sign-in.
4. **Shadow.** For each job it will take over, the new agent runs its own copy alongside the original and records results. The original stays the owner of record.
5. **Cut over.** When the shadow has matched the original for a few runs, you agree, the new agent becomes owner in `JOBS.md`, and you switch the original off in the old agent's scheduler. Then the old agent is marked `left`.

## What carries over and what does not

| Carries over | Does not |
| --- | --- |
| Preferences, rules, learnings | Credentials and connector sign-ins |
| Projects, people, open loops | Running scheduled jobs |
| Job definitions and their history | The old agent's private memory and chat history |
| Feedback in your words | Anything never written to the diary |

That last row is the real lesson. The diary is only as good as the nightly consolidation that fills it. An agent that keeps everything in its own memory and writes nothing down leaves nothing behind.
