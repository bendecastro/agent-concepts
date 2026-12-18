# Reading check: body edits after tested 2026-12-10

Date: 2026-12-18. Item: 287 (clear stale-test hits). Method: each body commit since `tested:` read as a word diff (`git show --word-diff=plain <sha> -- concepts/bc-domain-modeling/body`).

| Date | Commit | Change | Why no pressure test |
|---|---|---|---|
| 2026-12-16 | 394802ad | Description: "update glossary.md" → "update the glossary". Glossary fallback path changed from root `glossary.md` to `docs/glossary.md`. `bc-teach` glossary sentence reworded to the glossary role. | Path and role wording only. The legacy-glossary rule (record a proposed name in the handoff, do not rename without agreement) is unchanged, and its results file `pressure-legacy-rename-proposal-results-2026-12-10.md` predates the commit. |

No rule branch changed after 2026-12-10.
