# Upgrades between releases are tested

Why: the fresh-install test checks the same names twice. An update that does nothing passes.
Done when: before npm publication, the documented skills upgrade in one home replaces old bytes, removes a file and delivers a new one. Skipping the upgrade fails.
Stage: later
Blocked by: nothing
Kind: tests
Source: repository report 2026-12-26
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra
Weight: detect stale installs once per release → extend one real copy route, not a registry emulator or second suite
Plan review: pending

## Requirements

1. Users get the candidate's files. Checked: `scripts/fresh_install_test.py` (F):550 `sources = install_sources(ref)`, :574 `check_listed("after install", expected, listed, …)`, :586–587 `agent.update()` then `check_listed("after update", expected, agent.listed())`. F:540 compares `set(listed)`. Even across `v0.21.0` and `77bed9f9`, `concepts/public-skills.json` is byte-identical.
2. Maintainers can distinguish refresh from upgrade. `docs/guides/releasing.md`:119–120 requires a green gate and stranger test before tagging; :150–154 installs the tag before publishing; :282–286 says “against the same tag” and gives a **broken Pi rehearsal**: install `npm:agent-concepts@<previous>` then `pi update --extensions`. The pin prevents the move (`README.md`:325 “updates then skip it”; `docs/decisions/0002-tagged-releases-for-strangers.md`:14 “Pi skips pinned packages”). This is a guide defect, not an updater defect.

### Which update?

- `README.md`:359–366,392–400: Claude Code and Codex “uninstall, then install again with the new tag”; marketplace refresh stays pinned. For `npx skills`, :489 “remove the skills and install again with the new tag”, **not** F:532 `"skills", "update", "-g", "-y"`. Use the old selection: `CHANGELOG.md`:184 says Pi and plugins stop shipping a removal but “A copy installed with `npx skills` stays installed without further updates.”
- Don't mistake redirects for leftovers. `docs/guides/releasing.md`:9–24 keeps renames “for at least one minor release”; `scripts/release_check.py`:116–117 checks `previous - current - removed`, not disk. Distributed stubs count as names (`skills/bc-plan-to-pipeline/SKILL.md`:6 “Load `bc-draft-to-ready`”; `docs/decisions/0006-station-names-follow-the-folders.md`:27).
- Unpinned Pi follows `latest` (`README.md`:325); F:250 “used in place, not copied”, :317 `self.source = [str(package)]` cannot test it. One npm package ships both kernel paths (`package.json`:150–154). Manual installs pin “copied bytes” (`README.md`:575); rerunning replaces the block (`packages/agent-kernel/install.py`:85 `content[:start] + block + content[end:]`).
- Contributor refresh `git pull --ff-only` plus redeploy (`README.md`:518): files follow the checkout, aliases relink, but retired names can dangle. `scripts/deploy-local-skills.py`:274,328 visits `for name, body in skills:` including `DEPLOY_ALIASES`; only uninstall scans `folder.iterdir()` (:207), including stale owned links (:139).

DECISION: agent choice (2026-12-26) — test all public skills, `skills@1.9.0`, agent `pi` (F:54 “real copies”). `docs/guides/install-packs.md`:6–7 accepts `<owner>/<repo>@<tag>` or “a local checkout path”. Use local paths; fetching CLIs and GitHub refs (F:145–149) needs network, neither input needs publishing. Use each revision's own guide :31 and `scripts/install_packs.py`:23 `load_listing(root)`; parameterize F:171 `ROOT / DOC_PATH` separately from source. `v0.21.0:README.md`:432–438,454–460 omitted `bc-council-create-plan`, `bc-audit-tests-and-ci` and `bc-design-powerful-simplicity` from both lists; current `README.md`:435–442,460–467 restores them.

### State model

DECISION: agent choice (2026-12-26) — check installed `bc-council-create-plan/references/` against `concepts/bc-council-create-plan/body/references/`. `git diff --no-renames --name-status v0.21.0 HEAD -- 'concepts/*/body/*' skills` shows changed `pass-contracts.md` (:7 “deliver just that phase's inputs”), added `improve-and-vote.md` (:1 “Delegated split”), **no deletion**. Seed `retired-upgrade-probe.md` only in the verified old install. Neither source changes.

| One F:185 `Sandbox`, sequential | Required result |
| --- | --- |
| Empty → install previous export | Exact old names and reference bytes/presence; probe unused in both sources. |
| Old verified → seed probe | Changed differs, retired present, added absent. For later pairs only, if identical append a stale marker to the installed changed file; if already present remove the installed added file. Log synthetic changes. |
| Prepared → remove previous selection | No listed skills. Never clear directories for the installer. |
| Removed → install candidate in same HOME | Exact candidate names, changed and added files byte-equal to candidate, retired absent even as a broken link. |
| Any failed command, unsafe copy, missing prerequisite or partial result | Nonzero naming phase and command, ref or path. Require independent regular copies inside HOME before modifying; never skip missing candidate witnesses. Preserve F:619–621 scratch cleanup. |

## Steps

- [ ] **Review the state model.** Blocked by: nothing. Story 1. Done when an independent reviewer approves ordering, version identities and partial failures. Out of scope: implementation.
- [ ] **Verify removal syntax first.** Blocked by: Review the state model. Story 1. Unproven: `README.md`:459–460 `remove … --skill` versus F:535–536 positional names. Try both forms against separate two-skill installs with the pinned CLI in disposable homes and npm caches. Done when only the named copy disappears. DECISION: agent choice (2026-12-26) — keep positional if equivalent; document positional if only it works, or adapt F if only the flag works. If neither works, report the upstream blocker, never fake cleanup. Out of scope: other agents.
- [ ] **Correct the Pi rehearsal.** Blocked by: Review the state model. Story 2. DECISION: agent choice (2026-12-26) — in releasing :284–286 use `pi install npm:agent-concepts` while `latest` is still previous, verify version, retain isolated HOME, `PI_CODING_AGENT_DIR` and npm cache through promotion, `pi update --extensions`, verify exact new version. If too late, report untested. Done when comparison with `README.md`:325–334 rejects the old pin and confirms the new sequence. Out of scope: running promotion.
- [ ] **Prove the skills upgrade.** Blocked by: Review the state model, Verify removal syntax first. Stories 1–2. Add explicit `--method npx-upgrade` outside default F:611 `args.method or METHODS`. Take first full `scripts/release_check.py`:33 `TAG_PATTERN` match from `git tag --merged HEAD^ --sort=-v:refname`; fail on shallow history or no match. Log tag and candidate SHA. `git archive` old `concepts`, `skills` and guide into scratch outside HOME; candidate is ROOT. Reuse F:511–536 `NpxSkills` for the table. Update releasing :282 with coverage and limits; clarify old selection and shared-agent caveat (`README.md`:417 “leaves them in place for the others”).
  - **Watched failures:** extend `scripts/tests/test_fresh_install_test.py`:141–158 (`test_npx_pack_alias_completes_without_the_unrelated_helper` fakes the CLI). Identical names, successful no-op → fail. Independently restore old bytes, retain retired file or omit addition after otherwise correct replacement. Exhaust all eight combinations; only all correct passes. Record each isolated failing path. Also break old setup, leave an extra name, omit a name, supply no previous tag and bypass removal; verify respective failures. Exercise identical-file fallback and stub retention.
  - DECISION: agent choice (2026-12-26) — avoid fetching history per push. In `.github/workflows/release.yml`:35–62 run this additional check on Ubuntu only in `install-tag`, with full history (:30 `fetch-depth: 0` currently only in `release-check`), after unchanged `--ref`, before `publish-npm` (`needs: install-tag`). Preserve both tag installs and `.github/workflows/gate.yml`:47,52–55,75–81 Ubuntu plus conditional macOS, “30 to 70 seconds”, pinned CLI, default suite and omitted-skill exit 3.
  - Done when targeted pytest and lint pass and the integrator records the pair, elapsed time and three paths from `python3 scripts/fresh_install_test.py --method npx-upgrade` on the untagged candidate with pinned CLI. Out of scope: other upgrade routes.

## Not included

- No automatic pruning, installer fork, alias-policy change or claims of cross-version coverage for plugins, Pi npm, linked checkouts or other agents.
- No tags, publishing, remote writes or stranger-test changes.

## Notes

Coordinate both edits to `docs/guides/releasing.md`. Extra cost per tag: Ubuntu full history instead of shallow, one local archive and three local CLI calls; duration unmeasured. No new discipline rules.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review, 1–3 min each | 1 plan, 1 model, 1 diff | Separate approvals | One diff | Check evidence |
| Local upgrade, unknown | 1 positive | Pinned CLI | All three paths | Review guide |
| Integrated gate, about 7 min | 1 per tree | Integration only | Same batch | Diff review |

## Outcome
