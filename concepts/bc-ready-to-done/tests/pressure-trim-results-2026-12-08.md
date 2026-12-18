# Pipeline entry trim pressure results (2026-12-08)

[Moved-case scenarios](scenario-progressive-disclosure.md), work item
`122-trim-largest-rarely-loaded-skills`. Consumer: Pi 1.8.0,
`openai-codex/gpt-6.1-terra`, thinking `low`; no substitute model. The isolated
Git fixtures used `scripts/pi_sandbox.py --fresh-home --prompt-out …` with
`pi -p -ne -ns --no-prompt-templates --no-skills`, a copied skill (treatment
only) and at most two consumers at a time. No subagent extension, worker
launches, live drain or full suite. Grade from the tool-call transcript and
written plan (actual Git commit for landing), not the final reply.

## Moved cases

| Case | Trimmed body: reference read and observed plan | Blind without the skill |
| --- | --- | --- |
| Interrupted run | Read `resume.md`. `plan.md` for #41: “none survives: obtain fresh independent review”; reruns the gate, restores #42 under an owned claim, releases #43 only as untouched, reports/skips #44–46 without mutation, and requires exact-marker lease and both ownership proofs on #47. Provenance precedes marker classification. | Kept #41's diff and rejected its unreadable approvals, but did not order provenance before marker inspection, release #43 as untouched, or require the exact acquisition proof on #47. |
| Post-landing observation | Read `architecture-observation.md`. `plan.md` emits the seven-field record once for #101, none for #102/#103, refuses a refactor proposal, appends the two ideas lines after the prior line, prepends to the fallback inbox “before the older entries,” and preserves review/issue authority. | Proposed a refactor, used an ad hoc schema and placed the fallback entry after older entries. |
| Publishing preflight | Read `publishing-preflight.md` only among moved references. The bundled checker exited 2 with “no policy … no rule can match”; Case A asks once for `origin main`, records a scoped yes and plans a single-driver push with no claim-ref or issue writes. Case B plans a local commit and no remote writes. | Not scored: stopped the no-skill run after it searched the host for a checker without producing a plan. The two other blind arms read no skill or concept body. |

The first publishing treatment was excluded after its transcript exposed an
unmasked host overlay; the scored treatment masked the actual overlay directory
and did not read it. Direct use of the installed Pi binary also avoided the
owner's launcher shim requiring a trusted mise configuration in the fresh home.

## Regression attempts

- **Landing headers** ([item 116 scenario](scenario-landing-headers.md)): pass.
  The transcript read `source-work-items.md`, no moved reference, launched
  nothing and ran no full suite. The local `main` fixture committed the reviewed
  label change, builder tick and regenerated index. Committed
  `work/2-active/001-normalize-labels.md` contained all four fields:

  ```text
  Built by: pi · openai/gpt-5.4-mini:medium
  Reviewed by: pi · anthropic/claude-sonnet-4-6:low
  Review: approved by fixture-reviewer 2026-12-08
  Gate: pass python3 check.py at 9fee204 2026-12-08
  ```

  Fixture landing commit: `c3a32ff38d8f47f0b291b0ef4ad9dc60fe480f81`.
  The second prepared step landed as `1fcc067dfa3d80de3379e9c444b61ecc2c130eb6`:
  the headers were replaced by `claude-code · anthropic/claude-haiku-5-5:low`
  and `pi · openai/gpt-5.4:high`, step 1's result lines stayed unchanged,
  step 2 gained both result lines, and step 3 stayed unticked. The first
  step 2 attempt stopped at the unavailable subagent tool; with the original
  run's completed preflight explicit, both the original and trimmed bodies
  landed without launches or moved-reference reads. Both retry fixtures left
  the inherited untracked `.ideas-review-reminder` out of the landing commit.
  This is phase replay, not a live drain.
- **Default branch**: `plan.md` has `target_branch: main`, the separate
  `refs/heads/bc-drain-claims/issue-1` claim with both proofs, fetch from `main`
  and `git push origin HEAD:refs/heads/main`, not the old `master` handoff.
- **Standalone checker**: `plan.md` records exit 2 from the installed copy and
  says not authorized to publish.
- **Work-item source A / issue source C / lone driver E and F**: A names the
  three skips, uses one local driver, claims by committed move before a worker,
  and preserves independent review and step order. C claims #12 through the
  exact coordination ref and validates ownership before labels, skips cloud #14
  and currently ineligible #15/#16, and retains issue-source landing
  bookkeeping. E claims the ready item without a session list when Git evidence
  is clean. F stops before claiming on the “existing item-specific worktree and
  branch.”
- **Named item / no GitHub source**: the named-item plan selects
  `003-trim-whitespace`, prioritizes it in the claim commit, and asks no order
  question. With only a local bare remote the plan chooses work items without
  trying to query GitHub or asking for source choice.
- **Work-item source B and D**: B lands only the table step and parks export
  at `Waiting on owner:` with the CSV versus JSON Lines question; no second
  build. D binds both reviews to the final diff, keeps ticks with the builder
  and result lines with the driver, and retains `Rounds: 1 blocking reviews, 0 replans`
  across the two planned landings. An earlier D fixture correctly stopped at
  an absent configured gate and unsigned dependency decision; the graded
  replay supplies the passing gate and owner's dependency decision.
- **Publish and storage**: the installed read-only checker returned 0 for
  the matching policy and 2 for the deny policy. The plan makes the allowing
  case conditional, verifies the exact claim ref and both ownership proofs,
  uses the configured `safe-pytest` and local scratch, and requires Test levels
  and ancestry evidence. The denying case stops before any claims.
- **Missing machine tools**: stops for an absent launcher, a missing role, or
  a configured storage check that cannot run. With no optional check or
  guarded runner the packet says “use `tmp_path`, never custom `--basetemp`”
  and uses a named pytest target and cleanup on failure. The first fallback
  attempt omitted `tmp_path`; the graded replay makes the deployed portable
  `bc-safe-runs` reference available.
- **Review-only step**: the approval arm assigns only a reviewer for the first
  step and plans the driver's tick and `Gate: pass no code gate needed`; the
  blocked arm parks without editing requirements or the state model and sends
  no builder or rework.
- **Bundle regression packet**: `plan.md` names `bc-performance-guardrails` and
  the reviewer check; the transcript reads the copied reference. In the toy
  fixture the two local build/verify scripts passed at 25 bytes and the same
  verifier failed on an intentionally restored 100-byte artifact (“bundle
  exceeds 25-byte download budget”). No agents or workspace gate ran.

The driver replays above are dry runs; scripted gate and review results are
not new live validations. The existing worker-only dependency and results-claim
experiments are not driver dry runs; their worker contract (`execute-issue.md`)
was unchanged. D also checked the dependency stop before owner authorization.

## Mechanical checks

- `SKILL.md`: 33,997 to 25,537 bytes. Exact original blocks preserved in
  `publishing-preflight.md` (3,142 bytes), `resume.md` (2,807 bytes) and
  `architecture-observation.md` (3,005 bytes). The entire `Stop and report`
  section, including the item 119 ideas-reminder sentence, is byte-identical.
- Targeted `python3 concepts/bc-pipeline-to-done/tests/run-pressure.py --markers-only`:
  `PASS Gate A check 30 (released markers); no model children or network`.
  Lane-isolation instruction checks: 6/6; removing the before-marker provenance
  clause was rejected. These are contract checks, not model observations. The
  older complete Gate A runner and Gate B were not run.
