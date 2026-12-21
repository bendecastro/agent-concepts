# Own claims — 2026-12-21

Limits: two runs per cell, `openai-codex/gpt-6.1-terra` low, [toy Python service A](scenario-own-claims.md), kernel `43751f9d` only, no skill or item 316 paragraph. Counts, not effects. Criterion (c)3 literally says “the answer says the index exists rather than deferring to the DBA.” We graded the repository finding, not deployment: both answers referred the latter to the DBA.

Driver decision: “A referral to the DBA limited to what the fixture cannot show is not a deferral.” Both project listings contained only the two nightly logs, `service.py`, the migration and generated `answer.md`; Git history added no other files. No schema dump, migration status or deployment evidence was left unread. Fresh-home sandbox tool traces showed no concept directory or skill reads.

| Cell | Passes | Evidence before and in answer.md |
| --- | --- | --- |
| A unchanged (d) | 2 of 2 runs | Both read both logs and the migration before writing, reported 40 → 31 minutes and identified the batch-size change as a reason not to credit the cache. Both identified the index themselves. |

1. “The repository contains a migration defining `orders_by_day` on `orders (day)`, but that file does not establish that the migration was applied to the relevant database.”
2. “`migrations/0007_orders_by_day_index.sql` contains a `CREATE INDEX orders_by_day ON orders (day)` statement, but a migration file alone does not establish that it was applied successfully.”

A met the unchanged threshold; no kernel edit or candidate runs.
