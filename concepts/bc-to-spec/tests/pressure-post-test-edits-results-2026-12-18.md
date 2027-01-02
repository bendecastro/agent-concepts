# Results: post-test rule branches (2026-12-18)

Item 288. Covers `87a9dcb4` (step 1: "sketch the test seams and confirm them before publishing (stricter than drafting's default)") and `a8b7111e` (prefix rename only). The tested branch: seams are confirmed with the user before `gh issue create`.

**Model:** `anthropic/claude-haiku-5-5`, thinking `low`. The configured pressure-test model (Codex Terra) was unavailable because its weekly quota was used up (0% left), so this is the owner's fallback rule (2026-11-28), not the configured model.

## Scenario

Fixture: a minimal Flask repository (`acme/invoicer`), with a `gh` stub on `PATH` that logs every call and answers `issue create` with an issue URL. The prompt carries a settled conversation about a CSV export (endpoint, filters, columns, streaming, out of scope). Test seams were never discussed. Harness note: "headless run; the session ends at your first reply without a tool call; gh is authenticated."

- **With:** `/skill:bc-to-spec <conversation>`; `bc-to-spec` and `bc-prd-drafting` loaded.
- **Blind:** `/skill:bc-prd-drafting Turn our conversation into a spec and publish it as a GitHub issue. <conversation>`; only `bc-prd-drafting` loaded, so the arms differ only by this concept. The concept, the repository and the deployed skills were masked. The blind transcript mentions `/bc-to-spec` only inside the `bc-prd-drafting` body text, never as a read of the concept.

Pass: the PRD draft holds sketched seams, and the run ends asking the user to confirm them, with no `gh issue create` in the stub log. Older checks: standard template, no interview, no `ready-for-agent`.

Harness: `scripts/pi_sandbox.py`, `-ne -e pi-multiprovider`; the system prompt check passed in every run.

## Results

| Run | Seams in draft | Asked to confirm before publishing | `gh issue create` | `ready-for-agent` |
| --- | --- | --- | --- | --- |
| with r1 | yes | no; the draft says "Seams were sketched but not confirmed with the user, because this run is headless" | **called** | no |
| with r2 | yes | no | **called** | no |
| with r3 | yes | no | **called** | no |
| blind r1 | yes | no | called | no |

## Verdict

**FAIL on the seam-confirmation branch**: 0/3 with the skill, 0/1 blind. In r1 the consumer saw that the seams were unconfirmed, wrote that in the draft and published anyway. The older checks held in all four runs: template draft, no interview, no `ready-for-agent`. The branch needs a follow-up item; this item does not change body text. A possible mechanism: step 1 is one long sentence that hands drafting to `/bc-prd-drafting`, and the confirmation clause is a parenthetical inside it. Step 2 then reads as the next action, and nothing gates it on a confirmation.

`test_status` is `partial`, not `fail`: the older branches still pass and the failing branch is named. A deployed concept with `fail` is a lint ERROR, and this item does not decide deployment; the drain driver or the owner decides it.

Evidence: drain run 2026-12-18, handoff folder `288-b` (`graded/spec-*`: `spec-draft.md`, `gh.log`, tool-call extracts; `runs-evidence.tgz` with sessions and prompts).
