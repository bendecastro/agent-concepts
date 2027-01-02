# Reading check: body edits after tested 2026-12-10

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a word diff (`git show --word-diff=plain <sha> -- concepts/bc-handoff/body`).

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-12-16 | 394802ad | Without a "Where things go" table, the glossary path is now `docs/glossary.md` (was `glossary.md`). | Path pointer only. The handoff rules are unchanged. |

No rule branch changed after 2026-12-10. The rules tested by `pressure-non-git-store-2026-12-10.md` are unchanged.
