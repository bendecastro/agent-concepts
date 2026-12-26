# Setup and compatibility names — reading checks, 2026-12-26

- `MIGRATIONS.md`: followed both search references to “Remove the retired global search from the vault read path”. `bc-wiki-maintain`'s `wiki_lint.py` accepts `--json` or `--verify-classify FILE`, not registration. Arrival versions, project agents and the visible-layout promotion no-op remain. Map edits use current non-comment lint entries and existing in-vault pages only; outside paths stay code. The comparison still rejects unequal broken or ambiguous counts and increased orphans. Restore, inspect classification and rerun before continuing. No migration run.
- `SKILL.md` closeout: the `bc-setup-project` install in `docs/guides/install-packs.md` brings domain modeling, naming, teach and wiki maintenance. None of `bc-idea-to-draft`, `bc-draft-to-ready`, `bc-prototype`, `bc-improve-codebase-architecture` or `bc-ready-to-done` is included. Each has a same-named pack there. Advice only; no install or load.
- Read each alias alone, then with its pack. Each missing target stops with its **alias** pack, and each matching pack in the guide contains the target below. The opening “This skill was renamed. Load” and backticked target still match both `public_skills.py` and `fresh_install_test.py`. With `bc-design` present, `bc-ui-design` leads to its actual-terminal capture recipe (columns × rows), not an install request.

| Alias pack | Target |
| --- | --- |
| bc-delegate-investigation | bc-swarm |
| bc-pipeline-to-done | bc-ready-to-done |
| bc-plan-to-pipeline | bc-draft-to-ready |
| bc-triage | bc-idea-to-draft |
| bc-ui-design | bc-design |

No model runs. Aliases have no concept node; this records the shared stop rule once.
