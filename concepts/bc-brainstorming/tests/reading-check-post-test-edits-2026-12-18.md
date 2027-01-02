# Reading check: body edits after tested 2026-07-16

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a diff (`git show <sha> -- concepts/bc-brainstorming/body`), with a rename-normalised comparison for the bc- rename.

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-11-25 | a8b7111e | `name:` line and handoff-skill references renamed to `bc-` names (`writing-plans` → `bc-writing-plans`). | Rename only. After name normalisation the body is identical. |
| 2026-11-27 | 4b05ddf4 | An existing checklist line gained a `<!-- trigger-allow: ... -->` comment. | Annotation only. The line's text is unchanged. |
| 2026-12-07 | f52c897a | `naming-things` reference renamed to `bc-naming-things`. | Rename only. |
