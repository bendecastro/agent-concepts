# Releasing

How a maintainer cuts a release of the public skills. People outside this repository install
tagged releases, never `master` ([decision 0002](../decisions/0002-tagged-releases-for-strangers.md)),
so a release is a deliberate step. Tags are `vMAJOR.MINOR.PATCH`.

## Renaming and removing skills

A renamed skill keeps its old name working across every install method that can carry it
for at least one minor release. Announce the rename and its earliest removal version under
`### Renamed` in the changelog. At removal, write a separate ``- `<old-name>`: <reason>``
entry under `### Removed` in that release. Only the leading backticked name counts, and an
entry inside an HTML comment or fenced code block does not. Alias names follow the `bc-`
prefix rule like any public skill. The
release check compares the previous release tag's public skill names with this release
and rejects an unannounced disappearance. Fetch tags and history before running it.

Local deployments use the alias map in `scripts/deploy-local-skills.py`. For distributed
installs, put a compatibility `SKILL.md` under `skills/<old-name>/` which says it was
renamed and loads the new skill. The generated public list records the stub and its target:
regenerate the public list, Pi package, plugin manifests and install packs with the
corresponding `scripts/lint.py --write-*` commands. Pi uses `pi.skills` and npm `files`;
Claude and Codex use their plugin skill paths; `npx skills` discovers the stub and the
all-skills command explicitly includes it. Aliases count as installable names, not concepts,
so they have no concept status or relationship node. See the
[changelog entry for `bc-ui-design`](../../CHANGELOG.md#bc-ui-design-rename) for its earliest
removal version.

## Before you tag

An agent starts these steps only when the publish check in step 8 answers `MATCH:` for the tag or the owner has said to release this version; otherwise it prepares the release and asks ([AGENTS.md](../../AGENTS.md), Release).

1. Pick the commit to release, normally the tip of `master`. Check that its `gate` workflow
   run is green, including `fresh-install` on Ubuntu, and on macOS if it ran. The gate runs
   macOS only when a push changes install files (the list is in `gate.yml`), because GitHub's
   free macOS runners are scarce; the `release` workflow installs every tag on macOS before
   npm publishes it (step 9).
2. Check that every changed rule held a pressure test. Run `git diff <last tag>..HEAD --
   'concepts/*/body/*'` (quoted, with the trailing `/*`: unquoted, the shell expands the glob and misses concepts removed since the tag; quoted without `/*`, git matches nothing) and sort each discipline concept's changes since its `tested` date
   (see [status.md](../status.md)) into two kinds, recorded in a release audit under
   `docs/research/release-checks/<date>-release-audit-<version>.md`:
   - **Rule changes** add or change a stop, a requirement or a prohibition. Each needs a held
     pressure test after the change (see the Test operation in `AGENTS.md`). A rule repeated
     across skills is tested once, in one of them; the audit names that test for the others.
     A one-sentence mechanical rule (one fixed action at a named moment, nothing to weigh; for
     example "stop if the tool is missing") may be checked by reading instead.
   - **Wording changes** (renames, links, moved text, plainer wording with the same meaning)
     need no retest.
   Optionally rerun the [modularity scan](modularity-scan-brief.md): before writing a rule, use `rg` to search concept bodies for its owner; if owned elsewhere, load it or mark a tracked `copy-of`, and if already held by two other concepts, split it into a module.
   No concept may be under "Needs testing". Why: retesting every edited skill made each
   release wait on dozens of runs, so fixes stopped reaching users.

   **Minor releases also rerun the private-versus-public comparison.** A maintainer whose
   sessions load a private layer (always-loaded instructions, preference files, Pi
   extensions, agent roles, private concepts and overlays, helper commands) cannot see what
   a stranger lacks. Compare that layer with the public bodies in three reports, one per
   surface, in a run folder outside the repository:
   - **rules:** every rule in the private instruction and preference files;
   - **Pi extensions:** behaviour each private extension or role adds to a session;
   - **concepts, overlays and helpers:** each private concept, skill overlay and helper
     command a public body relies on.

   Sort each finding into **PUBLIC-GAP** (a stranger has nothing for it), **PUBLIC-PARTIAL**
   (the public body covers part of it) or **PRIVATE-RIGHT** (it is personal or machine-bound
   and stays private), with the private source, the public file that would own it and the
   risk to a stranger. File each gap or partial as a work item that generalizes the rule
   and leaves the maintainer's specifics private, and name the run folder in the release
   audit. Where the private layer lives on your machine belongs in a private overlay, not
   here: if `~/.config/agent-concepts/overlays/releasing.md` exists, read it for the paths to
   compare. Why: rules the maintainer relies on stayed private for weeks
   unnoticed, among them the review-loop stop rule, because nothing checked what strangers
   were missing.

   **Minor releases also prune the kernel.** `scripts/lint.py` fails when
   `concepts/agent-kernel/body/AGENT-KERNEL.md` exceeds `MAX_KERNEL_BYTES` in raw UTF-8 bytes,
   including line endings. Shorten or delete text first. Raising the budget requires the owner's
   consent and test results in `concepts/agent-kernel/CONCEPT.md` showing that the added text
   improves behaviour.
   Before adding kernel text, and at least once per minor release, rerun the blind-baseline
   deletion audit on the configured pressure-test model: pick the generic-practice clauses, run
   each 3 times with the kernel hidden, and delete every clause that passes 3/3 in a scenario that
   tempts a violation and is not a contract (an untempted pass keeps the clause). Subtract the
   number of UTF-8 bytes deleted from the previous budget to preserve spare capacity. Method and fixtures:
   [the 2026-12-07 audit](../research/2026-12-07-kernel-deletion-audit/README.md). Why: every rule
   had an entry test and none had an exit test, so clauses current models follow untold kept
   costing attention on every turn.
3. Set the version. Its one home is `version` in `package.json`. Edit it, then run
   `python3 scripts/lint.py --write-plugin-manifests` so the Claude Code and Codex plugin
   manifests and the Claude Code marketplace carry the same version.
4. Add the release to `CHANGELOG.md`: move the `Unreleased` items under a new
   `## [MAJOR.MINOR.PATCH] - YYYY-MM-DD` heading, written for people who install the skills,
   and update the comparison links at the bottom.
   Then replace the old tag with the new one everywhere in the
   [Install section of the README](../../README.md#install), including "The newest release is",
   and the old version in the Pi pin example (`npm:agent-concepts@MAJOR.MINOR.PATCH`) and in
   every `npx -y agent-concepts@MAJOR.MINOR.PATCH kernel install|remove ...` line and table
   row. The Pi install itself names no version.
5. Run `python3 scripts/release_check.py vMAJOR.MINOR.PATCH`. It exits nonzero when any
   description's version differs from the tag, `CHANGELOG.md` has no entry for it, or the
   README's Install section does not name the tag or still names another one, does not show
   the unpinned `pi install npm:agent-concepts`, or pins `npm:agent-concepts@` or `npx -y agent-concepts@` to another version.
   It rejects any `Arrived in:` line that still says `unreleased` in staged concept bodies.
   It fails, with or without a tag, on `stale test: <concept> body changed <date> after tested
   <date>`: a commit touched that concept's `body/` on a later day than its `tested:` date and
   its `tests/` holds no results (or `reading-check`) Markdown file dated on or after the body
   date. Clear it by rerunning the test and filing its dated results file, then updating
   `tested:`. A shallow clone cannot be checked and fails too; fetch full history. Lint reports
   the same finding as a warning.
   It also scans the private personal-terms list (`AGENT_CONCEPTS_PERSONAL_TERMS` overrides
   `~/.config/agent-concepts/personal-terms.txt`) and fails if missing or the scan reports
   errors or cannot complete; lint's warning-only matches remain warnings. Stage your release
   changes first: it scans the staged snapshot from git (the bytes step 6 commits) and fails when a
   tracked file differs from it. CI has no private list and explicitly uses `--no-personal-terms`; strangers without
   a list may use the same opt-out. Run `python3 scripts/lint.py` too (0 ERROR).
6. Commit and push these changes. While the `gate` run on that commit goes, run the
   [stranger end-to-end test](../../scripts/stranger-end-to-end.md) on the same commit, from the
   main checkout with that commit checked out:
   `STRANGER_SOURCE=pack EVIDENCE=<new dir> MODEL=<provider/id> THINKING=<effort> scripts/stranger_end_to_end.sh`.
   It installs what `npm pack` of the commit would publish. Go on to the tag only when the gate
   is green and the stranger test passed. The test writes
   that commit to `<EVIDENCE>/installed-revision.txt`; steps 7 and 11 use it. Record it and the
   result in the release audit in a later commit. If a check is missed, fix it on `master` and
   repeat steps 5 and 6 with the same version number, or ask the owner whether to release with
   the miss recorded. Why: run after publishing, this test failed 0.14.0, 0.16.1 and 0.16.3 when they were
   already on npm, and each fix cost another version.

   Start it detached, not inside a worktree worker. Estimate from the last comparable run’s
   console log: `== setup`, `== plan`, `== build`, `== review` and `== done` give UTC phase
   boundaries. If a phase overruns, revise the estimate using the remaining phases. After a
   driver change, flag the first estimate as uncertain rather than assuming the old timing still
   holds. Without a comparable log, allow roughly 30 minutes. Before waiting on it, check that
   its log shows `== setup`; a run that stops at once (for example on an existing `EVIDENCE`
   folder) waits for nothing. Grade it from its evidence files as that page says.

## Tag and push

7. Tag the commit tested in step 6, by its hash, because `master` may have moved since:
   `git tag -a vMAJOR.MINOR.PATCH -m "vMAJOR.MINOR.PATCH" "$(cat <EVIDENCE>/installed-revision.txt)"`.
8. Before pushing the tag, run this from the repository root:

   ```sh
   python3 scripts/publish-check.py --repo "$PWD" --remote "$(git remote get-url origin)" --tag vMAJOR.MINOR.PATCH --action git_push_tag
   ```

   `ASK:` (exit 2) means there is no applicable authorization; ask the owner before pushing.
   On `MATCH:`, verify the rule's `when` conditions yourself, then run `git push origin vMAJOR.MINOR.PATCH`.

## After the push

9. Watch the `release` workflow for the tag. It runs `release_check.py` for the tag, then
   installs the tag from GitHub with every method on Ubuntu and macOS
   (`python3 scripts/fresh_install_test.py --ref vMAJOR.MINOR.PATCH`), whose `pi-npm` method
   packs the tagged checkout with `npm pack`, checks the tarball and installs it in Pi. Then
   its `publish-npm` job publishes that version to npm on the `next` dist-tag (see
   [Publishing to npm](#publishing-to-npm)). `latest`, which `pi install npm:agent-concepts`
   and `npm install agent-concepts` follow, stays on the previous release. Last, its
   `github-release` job creates the tag's GitHub release with its `CHANGELOG.md` entry as the
   notes; GitHub's Releases page then labels it "Latest". If the job fails, create it by hand
   with `gh release create vMAJOR.MINOR.PATCH --verify-tag --notes-file <the entry>`.
   A macOS install job cancelled before it started (no runner was available) is a runner
   shortage, not a failed release: rerun it with `gh run rerun <run id> --failed`. Why: free
   macOS runners are scarce; the 0.16.1 release waited about 25 minutes on two such cancellations.
10. If it fails, do not move the tag. Fix the problem on `master` and release the next patch
    version; someone may already have installed the broken tag. A version on npm cannot be
    replaced either.

## Check `next`, then promote

A new version reaches people who installed from npm only when `latest` moves to it. Why:
the Pi package loads the agent kernel into every session,
so a bad version on `latest` reaches every stranger at their next update.

11. Check that the version on npm is what step 6 tested, and that it installs. From the
    repository root, once `npm view agent-concepts@next version` prints the new version:

    ```sh
    (
    set -eu
    version=MAJOR.MINOR.PATCH; tested=<commit from step 6>
    t=$(mktemp -d); trap 'rm -rf "$t"' EXIT; mkdir "$t"/src "$t"/tested "$t"/npm "$t"/home
    git archive "$tested" | tar -x -C "$t/src"
    (cd "$t/src" && npm pack --silent --pack-destination "$t/tested")
    (cd "$t/npm" && npm pack --silent "agent-concepts@$version")
    for d in tested npm; do tar -xzf "$t/$d"/*.tgz -C "$t/$d"; done
    diff -r "$t/tested/package" "$t/npm/package"
    HOME="$t/home" PI_CODING_AGENT_DIR="$t/home/.pi/agent" pi install "npm:agent-concepts@$version"
    echo "same contents, installs"
    )
    ```

    npm can take several minutes to serve a new tarball; if the download fails with a 404, try
    again. Any difference is a failure (step 13). Record the result in the release audit.
12. If it passed, check the promotion for the same release tag:

    ```sh
    python3 scripts/publish-check.py --repo "$PWD" --remote "$(git remote get-url origin)" --tag vMAJOR.MINOR.PATCH --action release_promote
    ```

    Before dispatching, while `latest` is still the previous release, install it unpinned in a
    throwaway Pi home: `D=$(mktemp -d); HOME=$D PI_CODING_AGENT_DIR=$D/.pi/agent pi install npm:agent-concepts`.
    Set both variables, because `PI_CODING_AGENT_DIR` wins over `HOME`. After `latest` moves, run
    `HOME=$D PI_CODING_AGENT_DIR=$D/.pi/agent pi update --extensions` and check that `version` in
    `$D/.pi/agent/npm/node_modules/agent-concepts/package.json` is the new one. Then run
    `rm -rf "$D"`. If `latest` has already moved, record the update as untested.

    `ASK:` (exit 2) means ask the owner before dispatching. On `MATCH:`, verify the rule's
    `when` conditions yourself, then run `gh workflow run release.yml -f action=promote -f version=MAJOR.MINOR.PATCH`.
    The `set-latest` job refuses a version that is not the one on `next`. Confirm with
    `npm view agent-concepts dist-tags` that `latest` is the new version.
13. If it failed, leave `latest` where it is. Fix the problem on `master` and release the
    next patch, which replaces this version on `next`. If anyone may have installed it from
    `next`, deprecate it as in [Withdraw a bad release](#withdraw-a-bad-release) step 2.

## Withdraw a bad release

Use this when `latest` points at a version that turns out to be broken. A version on npm
cannot be replaced, and npm allows unpublishing only in narrow cases (see
[npm's unpublish policy](https://docs.npmjs.com/policies/unpublish)), so a bad version is
withdrawn, not removed. Do the steps in this order:

1. Move `latest` back to the last good version:
   `gh workflow run release.yml -f action=rollback -f version=<good>`, checked with
   `publish-check.py` as in step 12. If the workflow cannot run, the maintainer runs
   `npm dist-tag add agent-concepts@<good> latest` while logged in to npm.
2. Deprecate the bad version, so every install of it prints a warning:
   `npm deprecate agent-concepts@<bad> "<what is wrong>; use <good>"`. Trusted publishing
   cannot run `npm deprecate`; it needs the maintainer's npm login and two-factor code, so
   an agent asks the maintainer to run it. An empty message (`""`) undoes it.
3. If the tag has a GitHub release, start its notes with
   `Withdrawn <date>: <what is wrong>; use v<good>.` (`gh release edit v<bad> --notes-file <file>`).
4. In `CHANGELOG.md`, add a line under the bad version's heading:
   `**Withdrawn** <date>: <what is wrong>; use [<good>].`
5. Fix the problem on `master` and release the next patch through the steps above.

Moving `latest` back does not downgrade anyone. Pi and npm update only to a higher version, so
people who already updated stay on the bad version until the fixed patch reaches `latest`. To
leave it sooner, they install the good version pinned
(`pi install npm:agent-concepts@<good>`) and go back to the unpinned install after the fix.

These steps were checked line by line against npm's documentation (trusted publishers,
`npm dist-tag`, `npm deprecate`, unpublish policy) on 2026-11-27 and have not been run
against the registry yet; the first real promotion is also the first run of `set-latest`.

## Publishing to npm

The release workflow publishes `package.json`'s version as `agent-concepts` through npm
trusted publishing: GitHub Actions proves the workflow's identity over OIDC, so no npm token is
stored anywhere. npm requires (per docs.npmjs.com/trusted-publishers) the `id-token: write`
permission, npm CLI 11.5.1 or later, Node 22.14.0 or later and a GitHub-hosted runner; the
workflow sets these. Provenance is attached with `--provenance` and needs the public repository
named in `package.json` `repository`. If this version is already on npm, the job prints a
notice and skips publishing instead of failing.

The same trusted publisher has **Allow npm dist-tag** turned on, so the `set-latest` job can
move `latest` without a token. npm's trusted-publishers page requires npm CLI 11.21.0 or later
for dist-tags over OIDC, and the job installs that. If npm still refuses, stop and ask the
maintainer; do not add a token.

A trusted publisher can only be connected to a package that exists, so the first release is
published by hand:

1. On the maintainer's machine, from a clean checkout of the tag: `npm login`, then
   `npm pack --dry-run` to review the file list (skill bodies, `packages/agent-kernel-pi/`, `packages/agent-kernel/`,
   README, LICENSE, package.json, nothing else), then `npm publish --access public`.
2. On npmjs.com, open the package's Settings → Trusted publishing, choose GitHub Actions and
   enter this repository and the workflow file `release.yml`. npm expires a new trusted
   publisher that has not published within 2 days, so connect it shortly before the next
   release, or delete and recreate it if it expired.
3. Optional, recommended by npm: in the same settings, require two-factor authentication and
   disallow tokens, so only the workflow can publish.

The tag's `release` run for that first version finds it on npm and skips publishing; every
later tag publishes from the workflow.

## What the fresh-install test runs for a tag

The test builds its own install commands in Python (it does not read or run the README's
commands), using the pinned agent versions in `.github/workflows/release.yml`. For `npx skills`
it runs the all-skills command and one pack command from [install-packs.md](install-packs.md).
The README commands must be kept matching by hand; the test will not catch a drift between them.
The packed Pi install also checks that the kernel reaches Pi’s assembled system prompt without
a model request. A weekly and manually dispatchable `latest agents` workflow runs the same
install test against npm's `latest` tag for each CLI, with read-only repository access and no
persisted checkout credential. On failure, a separate job with issue-write access opens or
comments on one issue it opened earlier. Reporting jobs run one at a time to avoid duplicate
issues; in a burst of failures GitHub may drop a waiting report, so not every failed run gets
its own comment.

`npx-upgrade` installs a copy of this checkout with one file changed, one added and one missing,
then installs the checkout over it and compares every skill file. The other methods run their
update commands against the same version, so moving a Claude Code or Codex plugin to a newer tag
is not tested: uninstall, then install again with the new tag. The Pi update is checked by hand
in step 12.
