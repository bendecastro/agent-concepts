# Upgrades between releases are tested

Why: the fresh-install test checks the same names twice. An update that does nothing passes.
Done when: before npm publication, the documented skills upgrade in one home replaces old bytes, removes a file and delivers a new one. Skipping the upgrade fails.
Stage: now
Blocked by: nothing
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: tests
Source: repository report 2026-12-26
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra
Weight: an upgrade that does nothing passes today → one more method in the existing test, two local CLI calls
State model: none, one sequential test in a throwaway home; nothing is saved between runs
Plan review: pi · anthropic/claude-opus-5-6 2026-12-26 — changes needed; its replacement plan adopted as written

## Requirements

1. **A do-nothing upgrade fails.** `scripts/fresh_install_test.py` (lines 574 and 587) compares the same skill names before and after an update, never file contents.
2. **The README names the route that works.** Measured 2026-12-26 with `skills@1.9.0`: `add` over an old install replaces each selected skill folder whole. `remove -g -a pi` leaves the files when another agent such as Codex is present, yet reports success. A skill missing from the new selection stays.
3. **The Pi rehearsal can succeed.** `docs/guides/releasing.md` (lines 284 to 286) installs a pinned version, which `pi update --extensions` skips (`README.md:325`).

DECISION: agent choice (2026-12-26) — the "previous release" is a scratch copy of this checkout with three edits, not the last tag. It needs no history, cannot break when a skill changes, and runs on every push. One real v0.21.0 → master upgrade was checked by hand.

## Steps

- [x] **Test the upgrade.** Blocked by: nothing. Files: `scripts/fresh_install_test.py`, `scripts/tests/test_fresh_install_test.py`.
  - Add `npx-upgrade` to `METHODS` and the module docstring. `run_method` hands it to its own function. It always uses local sources, even with `--ref`, as `pi-npm` does.
  - Copy `concepts`, `skills` and `.claude-plugin` from `ROOT` into a scratch folder outside HOME. In that copy's `concepts/bc-tdd/body` (use `HELPER_SKILL` and `HELPER_RELPATH`), append a line to `SKILL.md`, add `retired-upgrade-probe.md`, and delete `concepts/bc-tdd/body/scripts/confirm-red.py`.
  - In one `Sandbox`, use `NpxSkills` to add all skills from the copy, then add all skills from `ROOT` over them. After each add, run `check_listed`, then compare every public skill's installed files with its source folder (`concepts/<name>/body`, or `skills/<name>` for a redirect).
  - The comparison covers relative paths and bytes, ignores `__pycache__`, and counts a broken link as an extra file. A failure names the first differing paths.
  - Tests: one parametrized test with a fake CLI that copies from the source it is given, in the style of `test_npx_pack_alias_completes_without_the_unrelated_helper`:

  | The second `add` | Result |
  | --- | --- |
  | replaces each folder | passes |
  | exits 0 and does nothing | fails |
  | leaves the old `SKILL.md` | fails, naming it |
  | leaves `retired-upgrade-probe.md` | fails, naming it |
  | omits `concepts/bc-tdd/body/scripts/confirm-red.py` | fails, naming it |

  - Done when these tests and lint pass, and `--method npx-upgrade` passes once with the real `skills@1.9.0`. Record its time. No workflow file changes.
- [x] **Correct the instructions.** Blocked by: nothing. Files: `README.md`, `docs/guides/releasing.md`, `CHANGELOG.md`. Use the wording below. Done when lint passes.

## Not included

- Upgrade tests for plugins, Pi from npm, linked checkouts or other agents. No pruning of dropped skills, no tags, no publishing.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Real CLI upgrade, unmeasured | 1 | Pinned CLI | – | Edit the instructions |
| Diff review, 1–3 min | 1 | Both steps together | Yes | Check evidence |
| Full gate, about 7 min | 1 | Integrated tree | With the batch | Diff review |

## Wording

**`README.md:489`**, replace the lead-in with:

> **Refresh, for every agent** (stays on the release you installed):

and add after its code block:

> **To move to a newer release**, run the install command again with the new tag; it replaces each skill it names. A skill dropped from the new release stays until you remove it: the [changelog](../../CHANGELOG.md) gives the command.

**`docs/guides/releasing.md`, lines 282 to 286**, replace the whole paragraph with:

> `npx-upgrade` installs a copy of this checkout with one file changed, one added and one missing, then installs the checkout over it and compares every skill file. The other methods run their update commands against the same version, so moving a Claude Code or Codex plugin to a newer tag is not tested: uninstall, then install again with the new tag. The Pi update is checked by hand in step 12.

**`docs/guides/releasing.md` step 12**, add before "`ASK:` (exit 2)":

> Before dispatching, while `latest` is still the previous release, install it unpinned in a throwaway Pi home: `D=$(mktemp -d); HOME=$D PI_CODING_AGENT_DIR=$D/.pi/agent pi install npm:agent-concepts`. Set both variables, because `PI_CODING_AGENT_DIR` wins over `HOME`. After `latest` moves, run `HOME=$D PI_CODING_AGENT_DIR=$D/.pi/agent pi update --extensions` and check that `version` in `$D/.pi/agent/npm/node_modules/agent-concepts/package.json` is the new one. If `latest` has already moved, record the update as untested.

**`CHANGELOG.md`**, Unreleased, under Fixed:

> - README: with `npx skills`, move to a newer release by running the install command again with the new tag. Removing first can leave the old files when another agent is installed.

## Outcome

`scripts/fresh_install_test.py` has a new default method, `npx-upgrade`. It installs a copy of the checkout with one file changed, one added and one missing, installs the checkout over it, and compares every skill file. All four broken upgrades in its tests fail for the reason they name. With the real `skills@1.9.0` it takes about 1.8 seconds. Installing the v0.21.0 export and then this checkout over it, by hand, matched all 62 skill folders both times.

The README now tells `npx skills` users to run the install command again with the new tag. The Pi rehearsal in the release guide installs unpinned before promotion, so the update can move it. No live Pi update was run.

Diff review, 2026-12-26: changes needed. The README pointed to removal commands the changelog does not always give; it now gives one command itself, checked with two agents installed. Known limit: only `bc-tdd` differs between the two copies, so an upgrade that skipped every other skill would pass.

Full gate at `cb0edf91`: 2220 passed, 16 skipped.

Spent: 1h 19m active, 15.1M tokens, $11.54 (estimated; pi 5 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
