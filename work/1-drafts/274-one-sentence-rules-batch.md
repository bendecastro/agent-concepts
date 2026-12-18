# Five one-sentence rules, landed as one batch

Why: Five self-improve findings (2026-12-15 and 2026-12-16) each need one sentence, not a mechanism. The owner's planning triage on 2026-12-16 judged that a separate item, pressure test and review for each one would cost more than the problems they address. Sources: the old 274 (checks piped through `tail` before commit; a loose test double), 276 (fixtures without a real sample), 279 (plan fixes placed in notes), 281 (a missing shelf replaced by a drop), 270 (sleep loops waiting for pressure arms).
Done when: each of the five sentences below is in its home with its why, `python3 scripts/lint.py` reports 0 ERROR, and one reviewer has approved the combined diff against this item.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection reports 2026-12-15 and 2026-12-16); merged in the owner's planning triage 2026-12-16
Who else runs this: a web service with a CI gate (the exit-code sentence stops `make test | tail && git push`; the fixture sentence asks for one real request body in a parser test); a docs-only repository with no test runner (the exit-code and fixture sentences do not fire; the shelf sentence still applies if it uses a work pipeline).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
State model: none, instruction text only
Weight: five one-off findings → five sentences checked by reading, one gate and one review
Plan review: pending

## Requirements

Each rule is one sentence plus a one-clause why, adapted from `concepts/bc-prompting-agents/body/SKILL.md` blocks. Each is a one-sentence mechanical rule (one fixed action at a named moment), so `AGENTS.md` § Test allows a reading check instead of a paired pressure test. Record that reading check in each concept's `CONCEPT.md` status frontmatter and design notes.

1. **Read the check's own exit code before commit or push.** Home: `concepts/agent-kernel/body/AGENT-KERNEL.md` § Verification. Never pipe a check into another command (such as `| tail`) without `set -o pipefail`, and never chain a commit or push after it with `;`. Why: in one session a failing gate was committed twice because the exit code read was `tail`'s.
2. **Fakes and fixtures keep the real contract.** Home: `concepts/bc-tdd/body/SKILL.md`, next to the existing checklist line "fixtures preserve the claimed failure mode". A test double enforces what the real thing rejects at the seam it replaces, and a test of something that reads a real project file includes at least one sample copied from that file. Why: a stand-in that accepted what the real panel rejected passed the gate, and a closeout check whose fixtures lacked a blank line that every real entry has broke on first use. Do not touch `bc-code-review`.
3. **A fix to a plan goes in the text a builder executes.** Home: `concepts/bc-code-review/body/review-loops.md`, for plan reviews. It lands in Requirements, a step or the step's Done when; notes only record the history. Why: a builder follows Requirements and Done when, so fixes placed in notes were rejected for placement alone.
4. **A missing shelf means migrate or ask, never drop.** Homes: the "Only the owner can set drafts aside" rule in `concepts/bc-setup-project/body/scaffold.py` and the same rule in this repository's `.bc-agent/AGENTS.md`. When work-shelved is missing, run MIGRATIONS.md § Shelved work or ask the owner; never move shelved items to dropped. Why: ten drafts "shelved" into dropped vanished from the dashboard.
5. **Wait on exit markers, not sleep loops.** Home: `docs/guides/pressure-test-harness.md`. Have each arm write an exit marker and wait with your harness's completion wake, or one bounded command, never with repeated `sleep` calls. Why: 29 sleep calls cost 4125 s of child time in one drain. This guide is reference, not canon; one sentence suffices.

Kernel note: `283-weigh-additions` also adds one bullet to the kernel (§ Operating posture). The two edits are in different sections; whichever lands second rebases.

## Steps

- [ ] Land the five sentences. Blocked by: nothing. Stories: 1–5.
  Done when each sentence and its why is in its named home; `concepts/agent-kernel`, `bc-tdd`, `bc-code-review` and `bc-setup-project` record a dated reading check in their CONCEPT.md status frontmatter; `python3 scripts/lint.py --write-status` and `python3 scripts/lint.py` report 0 ERROR; the scaffold change passes `bc-setup-project`'s existing scaffold tests (search them for "set drafts aside"); one reviewer approves the combined diff; `.bc-agent/log.md` has one entry.
  Out of scope: pressure tests, new scripts or wait commands, a lint check, any `bc-code-review` standards clause about doubles, editing other projects' copies of the scaffold.

## Notes

The repetition lint could flag sentence 4 as a repeat between `scaffold.py` and `.bc-agent/AGENTS.md`; that pair already exists today, so follow the existing practice.

## Schedule: no slow steps

## Outcome

_To be filled when finished or dropped._
