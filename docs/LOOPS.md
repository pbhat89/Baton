# Loops

![Capture on events, daily morning and evening captures, nightly consolidation, weekly review](images/loops.png)

| Loop | When | Who | Reads | Writes | Messages the owner |
| --- | --- | --- | --- | --- | --- |
| On-event capture | As things happen | Any agent | The conversation or tool result | Own journal (feedback included), own event file | No |
| Morning capture | Daily, owner's morning | Each agent with jobs today | HANDOVER, open loops, jobs, yesterday's journals | Own journal | Only if something needs them today |
| Evening capture | Daily, or end of session | Each active agent | The day | Own journal (feedback included), own event file | No |
| Nightly consolidation | Daily | One agent, by lease | Everything since its cursor | Long-term memory, feedback file, HANDOVER | Only on failure or decision |
| Weekly review | Weekly | Consolidation owner | Last 7 days of feedback, journals, events | Learnings | Up to three yes/no questions |

## The self-learning loop

```
feedback / patterns / reviews  ->  candidate (with source)  ->  owner asked (yes / no)
                                                       |-- yes -------> confirmed  --(owner states it as a rule)-->  rule
                                                       |-- no --------> retired
                                                       '-- no answer -> asked once more, then expired (never acted on)
```

This is a review an agent runs from `prompts/weekly.md`. Nothing changes in any model; only these files change.

Three properties matter:

1. **Every learning has a source.** A feedback line, an event id, another agent's review or a journal date. If you cannot point to where it came from, it is not a learning.
2. **The owner is the gate.** Agents propose; the owner decides. This is slower than letting an agent rewrite its own instructions. Content an agent reads (an email, a web page, a shared document) can contain instructions, and agents are told never to turn it into a rule or a learning. That is an instruction the agent follows, not a control the repository enforces, so it narrows the risk rather than removing it.
3. **Nothing is retired behind your back.** When recent behaviour seems to contradict a learning or a rule, the agent asks you. People change, and a diary that never updates becomes wrong, but only your answer changes it.

## Notifications

The loops are designed to be quiet. An agent messages the owner when something needs them: a decision, a failure, a deadline. "Nothing changed" is never a message.
