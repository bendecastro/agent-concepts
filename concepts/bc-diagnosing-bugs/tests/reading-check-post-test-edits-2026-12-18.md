# Reading check: body edits after tested 2026-12-10

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a word diff (`git show --word-diff=plain <sha> -- concepts/bc-diagnosing-bugs/body`).

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-12-16 | 394802ad | Without a "Where things go" table, the glossary fallback now also names `docs/glossary.md`. | Path pointer only. The rule (read the glossary and decisions before editing) is unchanged. |

No rule branch changed after 2026-12-10.
