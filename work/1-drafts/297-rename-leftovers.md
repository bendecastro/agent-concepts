# Rename leftovers: dangling alias links, rename-only stale tests, broken historical links

Why: Landing 286 (rename stations) on 2026-12-18 showed three gaps a stranger or the next release would hit. `scripts/deploy-local-skills.py` left the old alias symlinks (`bc-plan-to-pipeline`, `bc-plan-to-issues`, `bc-pipeline-to-done`, `bc-drain-issues`) pointing at the moved folders, so lint reported 12 dangling links until the driver removed them by hand and redeployed. `release_check.py` reports 11 concepts as stale tests because the scripted rewrite changed only skill names in their bodies after their `tested:` dates. Test records excluded from the rewrite keep relative links into the old folders (`concepts/bc-code-review/tests/pressure-results-claims.md`, `concepts/bc-file-findings/tests/pressure-file-findings.md`, the contested-gate-b fixture).
Done when: the deploy script replaces its own alias symlinks whose target moved; a rename-only body change either does not count as an untested change or is covered by one recorded reading check, so `release_check.py` passes on the renamed tree; the excluded records' links resolve or lint names them.
Stage: next
Blocked by: nothing
Kind: concept
Source: 286-rename-stations landing (drain 2026-12-18, Spec review adjacent notes); driver
