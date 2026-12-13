# Journal

One folder per day, one file per agent: `journal/2026-12-13/claude.md`. Only the named agent writes its file, so agents never clash here.

Each file has two sections that the daily prompts fill:

```markdown
# 2026-12-13 · claude

## Morning
- Plan, due today, anything blocked

## Evening
- What happened, what the owner decided, what changed, what is still open
```

The nightly consolidation reads these and moves anything durable into long-term memory. Journals are kept as the raw record; archive old years into `journal/archive/` if the folder grows large.
