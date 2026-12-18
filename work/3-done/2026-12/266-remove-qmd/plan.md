# Remove bc-qmd and consumer qmd hooks (266-remove-qmd)

Why: Retiring the `bc-qmd` skill and removing all `qmd` assumptions from consumer skills, project scaffolding, wiki lint, deploy aliases, and relationship graphs so workflows no longer check for or invoke `qmd`.
Done when: the `bc-qmd` concept is deleted; `bc-pipeline-to-done`, `bc-triage`, `bc-setup-project`, and `bc-wiki-maintain` (including `scaffold.py`, `MIGRATIONS.md`, `wiki_lint.py`, and `CONCEPT.md` files) no longer require, cite, or invoke `qmd`; `README.md`, packaging, `CHANGELOG.md`, docs, `relationships.json`, and generated manifests/views are updated; and `python3 scripts/lint.py`, `scripts/release_check.py` (removed-skill validation), and the full test suite pass cleanly.
Out of scope: Host-side `qmd` teardown, scheduled job removal, or updates in external repositories and private machine configs.
Stage: next
Blocked by: nothing
Kind: chore
Source: bc-plan-to-pipeline
Who else runs this: Python CLI/library repo using scaffolded `.bc-agent/` docs (`bc-setup-project` / `bc-wiki-maintain`); TypeScript web/extension repo using `bc-pipeline-to-done` / `bc-triage` without any local `qmd` binary.
Planned: bc-plan-to-pipeline 2026-12-13
Planned by: antigravity · inherit
Plan review: approved for handoff by bc-drain-reviewer, 2026-12-13
Dependencies: none new

## Steps

- [x] Strip qmd from consumer skills, scaffold, and wiki_lint.py
  Covers: R1, R2, R4
  Blocked by: nothing
  Done when:
    - `concepts/bc-pipeline-to-done/body/SKILL.md`, `body/execute-issue.md` (including the driver `qmd` collection prior-art search step), and `CONCEPT.md`; `concepts/bc-triage/body/SKILL.md` and `CONCEPT.md` (removing the `bc-qmd` citation); `concepts/bc-setup-project/body/SKILL.md` and `CONCEPT.md`; and `concepts/bc-wiki-maintain/body/SKILL.md`, `body/wiki_lint.py`, `body/INSTALL-TIMER.md`, `README.md`, and `CONCEPT.md` no longer invoke, cite, require, or advertise `qmd` or `--qmd-entry`.
    - `concepts/bc-setup-project/body/scaffold.py` replaces the `qmd` paragraphs in `CANONICAL_VAULT_READ_PATH` with `wiki_search.py` and bounded lexical search (`rg`), `concepts/bc-wiki-maintain/body/SKILL.md` mirrors that updated block identically, and `concepts/bc-setup-project/body/MIGRATIONS.md` adds a dated removal note (leaving historical `Arrived in:` entries untouched).
    - `concepts/bc-setup-project/tests/test_visible_layout.py`, `concepts/bc-setup-project/tests/test_read_contract.py`, `concepts/bc-wiki-maintain/tests/test_visible_layout_lint.py`, and `concepts/bc-wiki-maintain/tests/test_wiki_maintain.py` pass with updated assertions.
  Out of scope: Deleting `bc-qmd` or editing `README.md`, `CHANGELOG.md`, `relationships.json`, or packaging aliases (done in step 2).

  Review: approved by bc-drain-reviewer-spec 2026-12-13
  Review: approved by bc-drain-reviewer-standards 2026-12-13
  Gate: pass targeted 4 test files at b2465e75 2026-12-13 via the guarded pytest runner

- [x] Delete concepts/bc-qmd/, update packaging/docs/relationships, and verify full gate
  Covers: R3, R4, R5
  Blocked by: Strip qmd from consumer skills, scaffold, and wiki_lint.py
  Done when:
    - The `bc-qmd` concept is deleted from the repository.
    - `README.md` removes the `bc-qmd` skill table link and `npx skills add`/`remove` command arguments; `scripts/deploy-local-skills.py` removes `"qmd": "bc-qmd"`; `docs/guides/workflows.md` removes the `bc-qmd` table row; `CHANGELOG.md` adds `- \`bc-qmd\`: <reason>` under `### Removed` in `[Unreleased]`; and `index.md` plus `.bc-agent/log.md` are updated.
    - `concepts/relationships.json` removes the `bc-qmd` node/edges and updates/removes the `bc-setup-project` -> `bc-wiki-maintain` edge mentioning step 9 and `--qmd-entry`, and `python3 scripts/lint.py` regeneration flags (`--write-relationships`, `--write-status`, `--write-public-skills`, `--write-pi-package`, `--write-plugin-manifests`, `--write-install-packs`) run cleanly.
    - `python3 scripts/lint.py` exits 0 with zero personal-term or broken-link errors, `scripts/release_check.py` accepts the `### Removed` entry, and the full test suite passes via the configured gate command.
  Out of scope: External repository updates, private overlays, and host teardown.

  Review: approved by bc-drain-reviewer-spec 2026-12-13
  Review: approved by bc-drain-reviewer-standards 2026-12-13
  Gate: pass lint, release check and targeted 4 test files at 5a21824b 2026-12-13
  Gate: pass scripts/gate at ce83128a (tree 7186de64) 2026-12-13

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
|---|---|---|---|---|
| Consumer skill targeted pytest (`test_visible_layout.py`, `test_read_contract.py`, `test_visible_layout_lint.py`, `test_wiki_maintain.py`) | 1–2 | Verify step 1 skill/scaffold/lint edits and vault-read-path parity | Yes, targeted test files in one pytest call | Inspect `README.md`, `CHANGELOG.md`, and `deploy-local-skills.py` |
| Local full gate (~7 min per AGENTS.md Step costs) | 1 | Final integrated verification after step 2 regeneration | Yes, single end-of-item gate | Draft commit message and `.bc-agent/log.md` entry |

## Outcome

Removed the `bc-qmd` skill and every consumer qmd hook. Step 1 (`5a21824b`) stripped qmd preflight, search, registration and `--qmd-entry` handling from `bc-pipeline-to-done`, `bc-triage`, `bc-setup-project` (including the scaffold vault read-path block, kept byte-identical to the `bc-wiki-maintain` mirror, and a dated `MIGRATIONS.md` entry) and `bc-wiki-maintain` (including `wiki_lint.py`), with the four named test files updated (254 passed). Step 2 (`ce83128a`) deleted `concepts/bc-qmd/`, removed the deploy alias, README/workflows/index entries, rewrote the setup-to-wiki relationship edge, regenerated the derived manifests and views, and recorded the CHANGELOG Removed entry; lint exits 0 and the release check accepts the entry. Both steps passed Tier 2 Spec and Standards approval with no findings. The combined `scripts/gate` on `ce83128a` (tree `7186de64`) passed lint, portability and the full suite (1089 passed, 5 skipped). The starting-tree baseline was red for one pre-existing lint error (the `bc-qmd` deploy symlink absent on the integrating host); deleting the concept removed its cause. Host teardown, other repositories and a versioned release remain separate work.

Spent: not measured (no agent session for this item was found)
