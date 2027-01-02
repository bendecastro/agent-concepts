# Prove a fresh Codex install can complete a task

Why: The fresh-install check lists installed plugins and exercises hooks. That does not tell a new user whether Codex can discover and use a skill to produce a correct result.
Done when: A repeatable, opt-in clean-install smoke test distinguishes installation from actual skill use on a small task, with one recorded real result and negative controls. Missing access is reported as blocked, never as success.
Stage: next
Blocked by: nothing
Kind: tests
Source: Owner selected the Codex stranger test from the ideas list, 2026-12-13.
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-12-13
Plan review: GPT-6.2 Sol approved with notes after fixes, 2026-12-13.
Rounds: 1 blocking reviews, 0 replans

## Requirements

1. A maintainer can run a bounded test on a specified revision without modifying their normal Codex home. Use the existing Codex plugin installation path in `scripts/fresh_install_test.py` and the isolation lessons from the Claude stranger smoke. Verify the supported CLI and authentication boundary before running. Use only already-authorized access without copying or rotating refresh tokens; never copy credentials into evidence or prompt for a login during unattended work.
2. A fresh consumer must discover an installed skill and use it on a disposable project without the source checkout, global skills or a prompt spelling out the answer. Choose a shipped, non-delegating skill with a discriminating observable result. Verify both the loaded skill's installed origin and an independently checked task artifact; a plausible response alone is insufficient.
3. Keep this separate from routine offline checks and release gates. No publication, changes outside the sandbox, full drain, or new mandatory provider. Bound execution and clean up on failure. Retain sanitized version, revision, invocation, verdict and evidence, not raw credentials or session data.

## Steps

- [ ] **Distinguish a real task from an install.** Blocked by: nothing. Covers 1–3. First probe the supported Codex CLI in an isolated home for a reliable installed-path read trace or equivalent provenance. If unavailable, stop with the version and missing evidence before building a grader. Then freeze a tiny fixture and grading key. With the existing test runner demonstrate rejection of a listed-but-unread skill, a host skill, missing or wrong artifact, and a timeout. Accept only the expected origin plus correct artifact. Check cleanup and distinguish unavailable access from task failure. Do not mock the grader. Done when the provenance probe succeeds and offline controls distinguish each failure. Out of scope: live scoring, inferring skill use from listing alone or adding telemetry to Codex.
- [ ] **Exercise the installed plugin.** Blocked by: Distinguish a real task from an install. Covers 1–3. Run the isolated Codex case on the pinned source and a no-skill control, grade the recorded evidence and document the repeat command and limits in the owning test guide. If the CLI cannot show provenance or authorized access is missing, report that exact blocker rather than weakening the pass condition. Done when the recorded installed case proves both origin and artifact, and the control cannot pass the origin check. Out of scope: release automation, changes to skills or acquiring credentials.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Clean consumer | One bounded provenance probe, one completed control and one installed case | Separate skill use from inference | Isolated homes, respect provider limits | Verify fixture and redaction |
| Full gate | Once on the combined tree | Check integration | Share with the batch | Review recorded evidence |

## Outcome

Dropped 2026-12-15 (owner chose to drop the live run, answer `b`). Unproven: a 2026-12-15 drain probe with codex-cli 0.177.4 in an isolated CODEX_HOME installed agent-concepts 0.16.6 and listed agent-concepts:bc-tdd in prompt input, but the isolated home had no login (`codex login status` exit 1; OPENAI_API_KEY and CODEX_API_KEY unset) and the item forbids copying the owner's tokens, so no skill-read event could be checked. The existing install-only check in `scripts/fresh_install_test.py` stays as is. No code changed.
