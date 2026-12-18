# Accuracy check: post-test edits (2026-12-18)

Item 288. Covers the commits after the 2026-07-22 check: `2d9c65c1` (the body replaced by `body/UPSTREAM.md`, a pointer to upstream), `bada27a3` and `790848ea` (cross-reference wording). `test_kind: accuracy`; no pressure run. Checked against upstream `ogulcancelik/herdr` (a clone at `HEAD` `fc0f99a5`, 2026-12-05) and the installed CLI.

## Checks

| # | Claim or check | Result |
| --- | --- | --- |
| 1 | `CONCEPT.md` pinned commit `08640bb3`: `SKILL.md` at that commit has SHA-256 `0786182f…b29f` | **pass** (fetched and hashed) |
| 2 | The deployed body (private layer, shadowing this concept) matches the recorded hash | **pass** (`0786182f…b29f`) |
| 3 | `body/UPSTREAM.md` / `CONCEPT.md`: "the upstream repository states no licence" | **fail**: `LICENSE` was added upstream on 2026-03-27 (`a57b9728`) and is present at the pinned commit; `Cargo.toml` declares `AGPL-3.0-or-later`, and the file says Herdr is dual-licensed |
| 4 | `body/UPSTREAM.md`: "`SKILL.md` at the repository root" | **fail** at upstream `HEAD`: moved to `skills/herdr/SKILL.md` on 2026-07-29 (`f6060cf6`); the root file is gone. The pinned link still resolves |
| 5 | "Install or refresh it through upstream's own channel" | **unclear, out of date**: the installed CLI (`herdr 0.9.5`) prints its own skill with `herdr --skill`. That output (SHA-256 `fbd9d502…3984`) equals upstream `HEAD` `skills/herdr/SKILL.md` and differs from the pinned body (30 insertions, 11 deletions). The deployed body is therefore the stale 0.7.4-era text. The private note that "Herdr ships no skill file of its own" no longer holds |
| 6 | Frontmatter: name `herdr`, explicit-request-only description, requires `HERDR_ENV=1` | **pass** for both the pinned and the current upstream body |
| 7 | Read-only session commands in a Herdr pane (`HERDR_ENV=1`) | **not run**: this session was not inside a Herdr pane (`HERDR_ENV` unset) |
| 8 | Deploy links under the three skill folders resolve | **pass**: all three resolve to the private-layer body, as intended by the shadowing arrangement |
| 9 | Provenance links (`github.com/ogulcancelik/herdr`, `herdr.dev/docs/agent-skill/`) | **pass** (HTTP 200) |

## Verdict

**Partial.** The pinned snapshot, its hash, the deployment and the metadata are accurate. The pointer body's licence claim was wrong when it was written (check 3). Its upstream location and its install guidance are out of date (checks 4 and 5). The deployed skill lags the installed CLI by two minor versions. These are reported for a follow-up and an owner decision: whether a licensed upstream now permits vendoring, and whether to deploy through `herdr --skill`. This item does not change body text. The 287 handoff already left the reference-only body (`2d9c65c1`) to the owner as question 2.

Evidence: drain run 2026-12-18, handoff folder `288-b/herdr/` (`pinned-SKILL.md`, `sha.txt`, `upstream-head.txt`, `upstream-license-and-move.txt`, `pinned-license.txt`, `herdr--skill-0.9.5.md`, `head-skills-herdr-SKILL.md`, `links.txt`, `herdr-version.txt`).
