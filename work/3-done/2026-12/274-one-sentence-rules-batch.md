# Four one-sentence rules, landed as one batch

Why: Four self-improve findings (2026-12-15 and 2026-12-16) each need one sentence, not a mechanism. The owner's planning triage on 2026-12-16 judged that a separate item, pressure test and review for each one would cost more than the problems they address. Sources: the old 274 (checks piped through `tail` before commit), 276 (fixtures without a real sample), 279 (plan fixes placed in notes), 270 (sleep loops waiting for pressure arms). Removed at plan review (2026-12-16): the old 274's test-double clause (it needs judgment, so a reading check cannot cover it, and `bc-tdd`'s existing fixture line and `bc-code-review` § Verify a guard can actually fire cover the neighbourhood) and 281's shelf sentence (a project without a shelf predates the shelf rule, so the sentence would never reach that agent; projects with the rule already have the folder and the upgrade check).
Done when: each of the four sentences below is in its home with its why, `python3 scripts/lint.py` reports 0 ERROR, and one reviewer has approved the combined diff against this item.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection reports 2026-12-15 and 2026-12-16); merged in the owner's planning triage 2026-12-16
Who else runs this: a web service with a CI gate (the exit-code sentence stops `make test | tail && git push`; the fixture sentence asks for one real request body in a parser test); a docs-only repository with no test runner (the exit-code and fixture sentences do not fire; the plan-fix and wait sentences still apply).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
State model: none, instruction text only
Weight: four one-off findings → four sentences checked by reading, one gate and one review
Plan review: reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-16; findings 1–7 applied; re-reviewer · anthropic/claude-opus-5-5:low (fallback), approve 2026-12-16

## Requirements

Each rule is one sentence plus a one-clause why, adapted from `concepts/bc-prompting-agents/body/SKILL.md` blocks. Each is a one-sentence mechanical rule (one fixed action at a named moment), so `AGENTS.md` § Test allows a reading check instead of a paired pressure test. Record that reading check in each concept's `CONCEPT.md` status frontmatter and design notes.

1. **Read the check's own exit code before commit or push.** Home: `concepts/agent-kernel/body/AGENT-KERNEL.md` § Verification. Never pipe a check into another command (such as `| tail`) without `set -o pipefail`, and never chain a commit or push after it with `;`. Why: in one session a failing gate was committed twice because the exit code read was `tail`'s. The kernel is at its line cap (`MAX_KERNEL_LINES = 112` in `scripts/lint.py`): append the sentence to the existing "Use targeted tests while working…" bullet so the line count does not change. Do not raise the cap.
2. **Fixtures include a real sample.** Home: `concepts/bc-tdd/body/SKILL.md`, next to the checklist line "fixtures preserve the claimed failure mode". A test of code that reads a real project file includes at least one sample copied from that file. Why: a closeout check whose fixtures lacked the blank line every real entry has broke on first use. Do not touch `bc-code-review`.
3. **A fix to a plan goes in the text a builder executes.** Home: the plan-review paragraph of `concepts/bc-code-review/body/review-loops.md` that begins "For drain plan checks and review-only steps". The fix lands in Requirements, a step or the step's Done when; notes only record the history. Why: a builder follows Requirements and Done when, so fixes placed in notes were rejected for placement alone.
4. **Wait on exit markers, not sleep loops.** Home: `docs/guides/pressure-test-harness.md`. Have each arm write an exit marker and wait with your harness's completion wake, or one bounded command, never with repeated `sleep` calls. Why: 29 sleep calls cost 4125 s of child time in one drain. This guide is reference, not canon; no test needed.

**Recording the reading checks.** For `agent-kernel`, `bc-tdd` and `bc-code-review`: write `tests/reading-check-<slug>-<date>.md` with the sentence, its moment and why it meets the one-sentence bar; set `tested:` to that date; append `; <date> reading check: <rule> passed (tests/reading-check-<slug>-<date>.md)` to `test_status`. Read each concept's `RELATIONSHIPS.md`; no edge changes are expected. Kernel copies are refreshed at the next deploy (`kernel-copies.json` drift lint warns until then).

Kernel note: `283-weigh-additions` also edits the kernel (§ Operating posture, inside an existing bullet). Neither edit adds a line; whichever lands second rebases.

## Steps

- [x] Land the four sentences. Blocked by: nothing. Stories: 1–4.
  Done when each sentence and its why is in its named home; the kernel is still at most 112 lines; the three reading-check files and status updates exist; `python3 scripts/lint.py --write-status` and `python3 scripts/lint.py` report 0 ERROR; one reviewer approves the combined diff; `.bc-agent/log.md` has one entry.
  Out of scope: pressure tests, new scripts or wait commands, a lint check, a test-double rule, any shelf rule, raising `MAX_KERNEL_LINES`.
  Review: approved by bc-drain-reviewer (tier-1) 2026-12-18

## Notes

`bc-plan-to-pipeline/body/replanning.md` is what a planner reads when applying findings; if it does not already send planners to review-loops.md, record it in `## Outcome` rather than adding a copy.

## Schedule: no slow steps

## Outcome

Done 2026-12-18. Four one-sentence rules landed with reading checks (04bdd63e); the kernel exit-code sentence was later removed by the v0.17.0 kernel deletion audit (3/3 blind on Haiku).
