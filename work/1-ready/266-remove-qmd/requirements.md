# Requirements: Remove bc-qmd and consumer qmd hooks (266-remove-qmd)

Status: approved
Owner: ben
Date: 2026-12-13
Source: bc-plan-to-pipeline

## Problem
The `bc-qmd` concept and its consumer hooks across project setup, triage, wiki maintenance, and pipeline execution assume an external `qmd` CLI/server that is being retired. Keeping dead registration checks, refresh flags, and search instructions misleads agents and clutters workflows.

## Requirements

### R1. Remove consumer qmd hooks from workflow skills and helper scripts
- `concepts/bc-pipeline-to-done/body/SKILL.md`, `body/execute-issue.md` (both the search rule and the `"search the driver's qmd collection and the tree for prior art"` step), and `CONCEPT.md`: remove `qmd` preflight checks, mode flags, and `qmd` prior-art search references.
- `concepts/bc-triage/body/SKILL.md` and `CONCEPT.md`: remove the `If qmd is installed... qmd query` search instruction and the `` `concepts/bc-qmd/` `` citation, relying on local search tools (`wiki_search.py` / `rg`).
- `concepts/bc-setup-project/body/SKILL.md`, `CONCEPT.md`, and `RELATIONSHIPS.md`: remove step 9 (`qmd` collection registration) and the `qmd is not promotion` paragraph.
- `concepts/bc-wiki-maintain/body/SKILL.md`, `body/wiki_lint.py`, `body/INSTALL-TIMER.md`, `README.md`, `CONCEPT.md`, and `RELATIONSHIPS.md`: remove `--qmd-entry` and `qmd registration` checks/instructions (handling historical benchmark wording accurately without prescribing `qmd`), and keep the mirrored vault read-path block in `concepts/bc-wiki-maintain/body/SKILL.md` byte-identical to `scaffold.py`.

### R2. Update project scaffolding and add migration guidance
- `concepts/bc-setup-project/body/scaffold.py`: remove the `qmd` paragraphs from the canonical vault read-path block (`CANONICAL_VAULT_READ_PATH`), leaving `wiki_search.py` and bounded lexical search (`rg`).
- `concepts/bc-setup-project/body/MIGRATIONS.md`: add a dated removal entry instructing existing projects to replace the scaffolded vault read-path block and drop `qmd` entries from `.bc-agent/references/agent-skills.md`, while preserving older `Arrived in:` history entries intact.

### R3. Delete concepts/bc-qmd/ and update packaging, docs, and release metadata
- Delete `concepts/bc-qmd/` completely.
- `scripts/deploy-local-skills.py`: remove the `"qmd": "bc-qmd"` alias entry.
- `README.md`: remove the `bc-qmd` skill table link (`concepts/bc-qmd/body/SKILL.md`) and `bc-qmd` arguments from the `npx skills add`/`remove` command examples.
- `CHANGELOG.md`: add `- \`bc-qmd\`: <reason>` under `### Removed` in `[Unreleased]` to satisfy `scripts/release_check.py`.
- `docs/guides/workflows.md`: remove the `bc-qmd` table row.
- `concepts/relationships.json`: remove the `bc-qmd` node and all incoming/outgoing edges, and update/remove the `bc-setup-project` -> `bc-wiki-maintain` edge (`when: "registering for search and linting a scaffolded project"`) that mentions step 9 and `--qmd-entry`; then regenerate derived manifests and docs (`--write-relationships`, `--write-status`, `--write-public-skills`, `--write-pi-package`, `--write-plugin-manifests`, `--write-install-packs`).

### R4. Update skill unit tests and keep all existing suites green
- Update `concepts/bc-setup-project/tests/test_visible_layout.py`, `concepts/bc-setup-project/tests/test_read_contract.py` (keep verified byte-for-byte parity between `scaffold.py` and `bc-wiki-maintain/body/SKILL.md`), `concepts/bc-wiki-maintain/tests/test_visible_layout_lint.py`, and `concepts/bc-wiki-maintain/tests/test_wiki_maintain.py` to reflect the removed `qmd` flags, checks, and scaffold text.
- Run `python3 scripts/lint.py` (must report 0 errors) and the repository full test suite after the final edit.

### R5. Scope and repository hygiene
- Keep all cross-repo/private host teardown out of this item (handled separately in the scripts repo item).
- Zero personal terms anywhere in modified files (`scripts/lint.py` personal-terms check must pass).

## Out of scope
- Host-side `qmd` uninstall, timer removal, private config cleanup, or edits in external project repositories.
- Editing immutable historical entries in `.bc-agent/log.md` or historical `Arrived in:` entries in `MIGRATIONS.md`.
