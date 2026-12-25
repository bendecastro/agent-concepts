# The kernel's size limit counts bytes, not lines

Why: the line cap no longer limits the kernel. At a constant 112 lines it grew from 16,446 to 18,369 bytes (`71cd560b` to `3c89eaaa`), because new rules were added to the end of existing lines. The cap also rewards long lines over readable ones.
Done when: `python3 scripts/lint.py` fails when the kernel is larger than 18,600 UTF-8 bytes, however its lines are broken, and the release guide says when that budget may rise or fall.
Stage: now
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · openai-codex/gpt-6.3-astra
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: tests
Source: bc-grilling
Settled:
- 2026-12-25 (owner, budget decision): replace the public kernel's line cap with a UTF-8 byte budget, initially 18,600. Keep the deletion audit. A later increase needs demonstrated behavioural benefit.
Who else runs this: nobody outside this repository, since `scripts/lint.py` is not in the npm package. A web shop or a handbook project that installs the kernel sees no change; a fork that edits the kernel gets the same check and may set its own budget.
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: a limit that no longer limits → change what the existing lint check counts, its tests and one guide paragraph. Rejected: a token count (depends on the model), keeping a line cap beside the budget (it still rewards long lines), a new script or guardrails page
State model: none, the check reads one file and stores nothing
Plan review: approved with notes by reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-25; verified 18,369 bytes before promotion

## Requirements

Checked at `cfb5b131`:

- `scripts/lint.py:589` has `MAX_KERNEL_LINES = 112`, and `lint_kernel_budget` counts `len(path.read_text(encoding="utf-8").splitlines())`.
- The kernel, `concepts/agent-kernel/body/AGENT-KERNEL.md`, is 18,369 bytes and 18,330 characters. The budget leaves 231 bytes.

1. The check counts the raw bytes of that file, including newlines and every byte of a multibyte character. Exactly 18,600 passes; 18,601 is an ERROR. Line count no longer matters.
2. The error gives the current size and the budget, and says to shorten or delete text first. It says that raising the budget needs the owner's consent and test results in the kernel's `CONCEPT.md` showing that the added text improves behaviour.
3. The deletion audit keeps its timing, method and rules. After it deletes text, the budget falls by the number of bytes deleted.
4. The Claude package's separate 10,000-character limit per hook (`CONTEXT_LIMIT` in `packages/agent-kernel-claude/hooks/session_start.py`) stays as it is. Fitting the budget does not prove that the package can split the kernel.

## Steps

- [x] **Lint limits the kernel by bytes**
  - Gate: pass pre-review round 1 at 854fed2e 2026-12-25
  - Review: approved by bc-drain-reviewer Spec 2026-12-25
  - Review: changes requested by bc-drain-reviewer Standards 2026-12-25
  - Gate: pass pre-review round 2 at 854fed2e 2026-12-25
  - Review: approved by bc-drain-reviewer Spec 2026-12-25
  - Review: approved by bc-drain-reviewer Standards 2026-12-25
  - Budget and Claude hook tests: 8 passed. After removing the file-writing property’s timing deadline, all 6 budget tests passed again. The driver updated the open draft’s budget reference.
  - Blocked by: nothing.
  - Covers: requirements 1 to 4.
  - In `scripts/lint.py`, replace `MAX_KERNEL_LINES` with `MAX_KERNEL_BYTES = 18_600`, count `path.read_bytes()`, and reword the comment, docstring and error. Keep the function `lint_kernel_budget` and its place in the lint run.
  - In `scripts/tests/test_lint_kernel_budget.py`, replace the line-cap tests, still calling `lint_kernel_budget`. Write fixtures as bytes, and watch each test fail for the reason given:
    - Many short lines: 500 lines, 1,000 bytes in all, pass. Today's check rejects them.
    - One long line of 40,000 bytes is an error. Today's check accepts it.
    - Exactly the budget passes. Fails when `>` is changed to `>=`.
    - One byte over, in a file with an `é` and fewer characters than bytes, is an error naming both numbers. Fails when the check counts characters.
    - Property (Hypothesis, already used in `scripts/tests`): any text padded to the budget plus a small positive or negative difference is an error only when the difference is positive. Pin a `\r\n` example one byte over; it fails when the check encodes `read_text()` instead of reading bytes. Use a `TemporaryDirectory` per example.
    - The real kernel still passes.
  - In `docs/guides/releasing.md`, "Minor releases also prune the kernel", replace the cap wording with requirements 2 and 3. Leave the audit's own rules alone.
  - Add a dated entry to `concepts/agent-kernel/CONCEPT.md`: the measure, 18,600, chosen by the owner on 2026-12-25, the growth in `Why:`, and the rule for raising it. Add a `.bc-agent/log.md` entry.
  - Update open work items that name the old limit. Today that is the `Done when:` line of `345-kernel-covers-own-claims-and-question-state`. If someone holds an affected item, tell them instead of editing it.
  - Done when: `python3 -m pytest -q scripts/tests/test_lint_kernel_budget.py scripts/tests/test_claude_kernel_hook.py` passes; `python3 scripts/lint.py` and `python3 .bc-agent/scripts/work_index.py --check` report no error; `rg --hidden MAX_KERNEL_LINES scripts docs/guides work/1-drafts work/1-ready work/2-active` finds only this item and any held item whose holder was told; and the handoff records each watched failure and the `bc-tdd` test levels (L1 the examples, L2 the property, L3 off in this project).
  - Out of scope: kernel text and its packaged copies, the hook limit, running a deletion audit, and past records (earlier `CONCEPT.md` and log entries, research, test results, closed items).

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round (1–3 min) | 1 | One small diff | Both review axes | none |
| Local full gate (about 7 min) | 1 | Integrated tree | Other small ready items | Prepare the closeout |

## Notes

- 2026-12-25: independent integration review approved the budget through the durable-fixes baseline at `89f2d2fa`. Recheck on the final integrated tree before batch closeout. The active claim carries across the planning handoff.

- Agent's choice, open to change: after an audit the budget falls by the bytes deleted. The guide's current "lower the cap to the new count" would remove the owner's spare 231 bytes at the next audit, even one that deletes nothing.
- `349-durable-fixes-by-default` is planned separately; neither item waits for the other. Whichever lands second rechecks the budget against the integrated kernel, using the limit then in force. If that kernel is over 18,600 bytes, do not raise this budget to make it fit.

## Outcome

Lint fails when the kernel exceeds 18,600 UTF-8 bytes, however its lines are broken (`51c44774`), and the release guide says when that limit may change. The kernel is unchanged at 18,369 bytes. Full gate at `f0f79904`: 2137 passed, 16 skipped.

Spent: 22h 12m active, 362.2M tokens, $329.67 (estimated; pi 122 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
