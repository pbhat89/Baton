# Jobs

| id | What it does | Owner agent | Cadence (owner TZ) | Status | Stop condition | Last verified run | shadow_of | backup | check by |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nightly-consolidation | Consolidate memory, rewrite HANDOVER | claude | daily 22:00 | verified | never | 2026-11-20 | | | |
| morning-capture | Plan the day | claude | weekdays 07:00 | verified | Alex turns it off | 2026-11-20 | | chatgpt | 07:20 |
| weekly-meal-plan | Draft next week's meals and shopping list | claude | Sunday 17:00 | verified | Alex turns it off | 2026-11-15 | | | |
| weekly-meal-plan-shadow | Same, as a trial | chatgpt | Sunday 17:00 | attempted | 3 matching runs, then Alex decides | | weekly-meal-plan | | |
| tile-delivery-watch | Check supplier order page for dispatch | claude | daily 12:00 | verified | tiles delivered | 2026-11-20 | | | |
