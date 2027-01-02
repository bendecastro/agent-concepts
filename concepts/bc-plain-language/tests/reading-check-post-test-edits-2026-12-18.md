# Reading check: body edits after tested 2026-10-17

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a diff, with a rename-normalised comparison.

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-11-25 | 2985f817 | Skill renamed for the 0.2.0 release; references updated. | Rename only. |
| 2026-11-25 | a8b7111e | `name:` line and skill references renamed to `bc-` names (`show-me` → `bc-show-me`, `prompting-agents` → `bc-prompting-agents`, `ui-design` → `bc-ui-design`, `research` → `bc-research`). | Rename only. After name normalisation the only residue is two prefix-only lines. |
| 2026-11-27 | fa24e1d9 | `bc-ui-design` reference renamed to `bc-design`. | Rename only. |
