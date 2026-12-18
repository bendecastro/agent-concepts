# Reading check: body edits after tested 2026-12-10

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a word diff (`git show --word-diff=plain <sha> -- concepts/bc-teach/body`).

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-12-16 | 394802ad | Glossary row and hybrid-host text now name the project's glossary role (default `docs/glossary.md`) instead of the root `glossary.md`. | Path and role wording only. The rule (add learner terms to the shared glossary; ask before removing or redefining a term) is unchanged. |
| 2026-12-16 | 9786a936 | Glossary path `glossary.md` (root) → `docs/glossary.md` in the glossary table row. | Path pointer only. |

No rule branch changed after 2026-12-10. The lesson-recap default (1e4b6c8f) predates the tested date and is covered by `pressure-lesson-recap-results-2026-12-10.md`.
