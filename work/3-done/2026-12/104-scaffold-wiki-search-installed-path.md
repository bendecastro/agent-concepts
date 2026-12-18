# Fix hardcoded wiki_search.py fallback path in scaffold

Why: `CANONICAL_VAULT_READ_PATH` in `concepts/bc-setup-project/body/scaffold.py` still falls back to `$HOME/.agents/skills/bc-wiki-maintain` when calling `wiki_search.py`, which fails after `pi install` places the package in Pi's package tree (the same failure `037-setup-find-installed-wiki-skill` fixed elsewhere).
Done when: `scaffold.py`'s vault read block and the matching pasteable/inline blocks in `concepts/bc-wiki-maintain/body/SKILL.md` locate `wiki_search.py` across `$AGENT_CONCEPTS`, symlinked installs (`~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`), and `pi install` package directories (`~/.pi/agent/npm/...` and `~/.pi/agent/git/...`), aligned byte-for-byte with unit tests passing.
Stage: next
Blocked by: nothing
Kind: bug
Source: 037-setup-find-installed-wiki-skill
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- Read `concepts/bc-setup-project/RELATIONSHIPS.md` and `concepts/bc-wiki-maintain/RELATIONSHIPS.md` before changing the contract; account for every incoming/outgoing edge.
- Update `CANONICAL_VAULT_READ_PATH` in `concepts/bc-setup-project/body/scaffold.py`, the matching pasteable `<!-- BEGIN canonical vault read path -->` block in `concepts/bc-wiki-maintain/body/SKILL.md`, and the inline `wiki_search.py` command block in `concepts/bc-wiki-maintain/body/SKILL.md`:
  - Check `$AGENT_CONCEPTS/concepts/bc-wiki-maintain/body` first when `AGENT_CONCEPTS` is set and holds `wiki_search.py`.
  - Otherwise iterate candidate directories with `test -f "$d/wiki_search.py"`:
    - `$HOME/.agents/skills/bc-wiki-maintain`
    - `$HOME/.pi/agent/skills/bc-wiki-maintain`
    - `$HOME/.claude/skills/bc-wiki-maintain`
    - `$HOME/.pi/agent/npm/node_modules/agent-concepts/concepts/bc-wiki-maintain/body`
    - `$HOME/.pi/agent/npm/node_modules/*/concepts/bc-wiki-maintain/body`
    - `$HOME/.pi/agent/git/*/concepts/bc-wiki-maintain/body`
  - Keep `CANONICAL_VAULT_READ_PATH` in `scaffold.py` byte-for-byte identical to the pasteable block in `concepts/bc-wiki-maintain/body/SKILL.md` (preserving existing lint/repeated-text exemptions or annotations as required).
- Keep the existing `If wiki_search.py cannot run...` fallback guidance intact.

Test seam: unit tests in `scripts/tests/` (and/or `concepts/bc-wiki-maintain/tests/`) calling the exact extracted bash snippet under `env HOME=<tmp_path>` with `wiki_search.py` placed in each supported install layout (Level 1), plus an alignment assertion against `concepts/bc-wiki-maintain/body/SKILL.md`.

## Steps

- [x] Read `RELATIONSHIPS.md` for both concepts and update `CANONICAL_VAULT_READ_PATH` in `concepts/bc-setup-project/body/scaffold.py` alongside the pasteable and inline lookup blocks in `concepts/bc-wiki-maintain/body/SKILL.md` so all installed `wiki_search.py` locations resolve deterministically.
  Done when: both files carry identical lookup blocks matching all listed install paths, and `python3 scripts/lint.py` exits 0.
  Out of scope: migrating already-scaffolded external vaults outside this repository or changing `wiki_search.py` search ranking.
- [x] Add alignment and shell-resolution tests in `scripts/tests/` covering `$AGENT_CONCEPTS`, `~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`, and `pi install` npm/git layouts, refresh local symlinks if needed, and pass targeted tests plus `scripts/lint.py`.
  Blocked by: Read `RELATIONSHIPS.md` for both concepts and update `CANONICAL_VAULT_READ_PATH` in `concepts/bc-setup-project/body/scaffold.py` alongside the pasteable and inline lookup blocks in `concepts/bc-wiki-maintain/body/SKILL.md` so all installed `wiki_search.py` locations resolve deterministically.
  Done when: new tests pass across all layouts (after failing on the old snippet for `pi install`) and `scripts/lint.py` exits 0.
  Out of scope: changing how `deploy-local-skills.py` or `pi install` lays out directories.

## Outcome

`scaffold.py`'s vault read block and both lookup blocks in `bc-wiki-maintain/body/SKILL.md` now search `$AGENT_CONCEPTS`, the symlinked skill folders and the `pi install` npm and git package trees, byte-for-byte aligned; new tests in `scripts/tests/` cover every layout. Deviation: the git package path uses the glob `$HOME/.pi/agent/git/*/*/*/concepts/bc-wiki-maintain/body` rather than an exact path.
