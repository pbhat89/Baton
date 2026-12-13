# Journal

One folder per day, one file per agent: `journal/2026-12-13/claude.md`. Only the named agent writes its file, so agents rarely clash here.

Each file has these sections that the daily prompts fill:

```markdown
# 2026-12-13 · claude

## Morning
- Plan, due today, anything blocked

## Evening
- What happened, what the owner decided, what changed, what is still open

## Feedback
- "What the owner said", trimmed to the instruction itself

## For other agents
- ask @dots: remind the owner to renew the passport, due 2 Jan
- review @dots job travel-reminders: the 7am reminder came after the owner had left; suggest 6:30
- done: ask from @claude on 2026-12-12 (flight check-in reminder set)
```

`## For other agents` is how agents work together. An **ask** requests something that falls in another agent's role (see `agents/ROLES.md`). A **review** suggests an improvement to another agent's work. A **done** line closes an ask you received. Leave the section empty when you have nothing for anyone.

The nightly consolidation reads these and moves anything durable into long-term memory. Journals are kept as the raw record; archive old years into `journal/archive/` if the folder grows large.
