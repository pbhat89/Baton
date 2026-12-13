# Loops

![Capture on events, daily morning and evening captures, nightly consolidation, weekly review](images/loops.png)

| Loop | When | Who | Reads | Writes | Messages the owner |
| --- | --- | --- | --- | --- | --- |
| On-event capture | As things happen | Any agent | The conversation or tool result | Own journal, event log, feedback | No |
| Morning capture | Daily, owner's morning | Each agent with jobs today | HANDOVER, open loops, jobs, yesterday's journals | Own journal | Only if something needs them today |
| Evening capture | Daily, or end of session | Each active agent | The day | Own journal, event log, feedback | No |
| Nightly consolidation | Daily | One agent, by lease | Everything since its cursor | Long-term memory, HANDOVER | Only on failure or decision |
| Weekly review | Weekly | Consolidation owner | Last 7 days of feedback, journals, events | Learnings | Up to three yes/no questions |

## The self-learning loop

```
feedback  ->  candidate learning  ->  owner confirms  ->  confirmed learning  ->  (owner's words)  ->  rule
                     |                       |
                     v                       v
                  retired  <------------  owner declines
```

Three properties matter:

1. **Every learning has a source.** A feedback line, an event id or a journal date. If you cannot point to where it came from, it is not a learning.
2. **The owner is the gate.** Agents propose; the owner decides. This is slower than letting an agent rewrite its own instructions, and safer: content an agent reads (an email, a web page, a shared document) can contain instructions, and none of it can reach the rules file.
3. **Learnings expire.** The weekly review retires learnings that recent behaviour contradicts. People change; a diary that never forgets becomes wrong.

## Notifications

The loops are designed to be quiet. An agent messages the owner when something needs them: a decision, a failure, a deadline. "Nothing changed" is never a message.
