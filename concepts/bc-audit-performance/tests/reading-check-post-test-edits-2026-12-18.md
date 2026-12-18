# Reading check: body edits after tested 2026-12-10

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a diff (`git show <sha> -- concepts/bc-audit-performance/body`).

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-12-16 | 394802ad | The glossary and decisions locations now come from the project's "Where things go" table, with `docs/glossary.md` as the fallback when no table exists. | Path and role wording only. The rule (use the project's glossary and decisions) is unchanged. |

No commit after 2026-12-10 adds or changes a rule branch. The report-format rules (standalone HTML default) were introduced before 2026-12-10 and are covered by `pressure-report-format-results-2026-12-10.md`.
