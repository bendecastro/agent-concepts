# Fix hardcoded wiki_search.py fallback path in scaffold

Why: `CANONICAL_VAULT_READ_PATH` in `concepts/bc-setup-project/body/scaffold.py` still falls back to `$HOME/.agents/skills/bc-wiki-maintain` when calling `wiki_search.py`, which fails after `pi install` places the package in Pi's package tree (the same failure `037-setup-find-installed-wiki-skill` fixed elsewhere).
Done when: `scaffold.py`'s vault read block resolves installed `bc-wiki-maintain` paths across supported install methods (including `pi install`) without hardcoding only `$HOME/.agents/skills/bc-wiki-maintain`, aligned with `bc-wiki-maintain`, with unit tests covering installed locations.
Stage: next
Blocked by: nothing
Kind: bug
Source: 037-setup-find-installed-wiki-skill

## Steps

- [ ] Align `CANONICAL_VAULT_READ_PATH` in `concepts/bc-setup-project/body/scaffold.py` and the corresponding block in `concepts/bc-wiki-maintain/body/SKILL.md` so `wiki_search.py` resolution checks package install paths as well as `$HOME/.agents/skills/` and `$AGENT_CONCEPTS`.
- [ ] Add unit tests in `scripts/tests/` verifying vault read commands locate `wiki_search.py` under both symlinked and `pi install` layouts, and run `scripts/lint.py`.

## Outcome

Pending.
