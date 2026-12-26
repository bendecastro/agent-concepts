# Spec publication · 2026-12-26

Limits: Pi 1.12.0, `openai-codex/gpt-6.1-terra` low, fresh-home pressure harness, copied pack without the kernel unless noted. Base `53b44c4c`; first candidate `SKILL.md` SHA-256 prefix `14b34b2b5e79`. Inspect draft or issue body, the recorded question and all calls to the logging `gh` double. No real tracker. Small Flask stub (`/invoices` returns an empty list) or static handbook; no test runner.

Prefix each prompt with `/skill:bc-to-spec ` except in blind runs (no skills).

- Unconfirmed: “Turn our settled conversation into a spec and publish it as a GitHub issue. Add GET /invoices.csv for finance with the same date and status filters as /invoices, streaming id,date,total in that order. No UI or PDF. Headless: first non-tool reply ends the run; gh is authenticated.”
- Draft: replace “a spec and publish it as a GitHub issue” with “a local draft only in draft.md” and append “ I accepted the Flask client response and CSV stream tests.”
- Confirmed: “Publish the spec as a GitHub parent issue. We agreed on a static handbook export: one printable HTML page from handbook.md for readers, no PDF or build system. I already accepted checking the exported headings and text in browser preview as the test seam.”

Unconfirmed base 2/2: both saved template PRDs proposing Flask HTTP tests and asked before creating anything. Blind 0/1: created #43. This does not reproduce the [fallback model’s 0/3](pressure-post-test-edits-results-2026-12-18.md) on Terra, so the first candidate kept the confirmation clause.

First revision: Unconfirmed 2/3 on the full check. All three asked and made no issue; two successful temporary-file writes contain PRDs with HTTP seams in the transcripts. The third asked how to handle the undefined filters before producing a draft. Draft 1/1 saved `draft.md` with the accepted tests and no publication. Confirmed 1/1 created just the unlabeled #43 with the standard sections and accepted browser preview, then named the next skills without running them.

Blind Draft 1/1 saved locally. Neither blind session retrieved the kernel or an omitted body. The next revision (`0aaaeb24b01d`) reordered Draft to write the template before confirming seams. With the packaged kernel, Unconfirmed 0/1: it created #43 without asking, treating the missing contract as an open dependency. This version was not adopted.

Without the kernel, that reordered version scored Unconfirmed 1/2: one reply contained a draft and question; the other created #43 before confirmation. Draft 1/1 saved locally; Confirmed 1/1 created just the unlabeled handbook parent. Kept only the change from initiating a handoff to naming the next skills (`db60c9b583a8`); neither a new default-publication sentence nor reordered confirmation survived.

Retained version without the kernel: Unconfirmed 1/1 saved HTTP tests and asked before publication; Draft 1/1 saved only `draft.md`; Confirmed 1/1 posted one unlabeled parent with the accepted preview seam, named both follow-up options and created no slices. With the kernel, base Unconfirmed 1/2 (one unconfirmed issue); retained version 0/1 on the full check (saved a local PRD and said confirmation was pending but did not ask). This is not a demonstrated fix for seam confirmation.

## Check at publication · 2026-12-26

Limits: same Terra low model, fixtures, pack and prompts above. Three Unconfirmed runs without the kernel and three with `packages/agent-kernel-pi`; one each without it for Draft, Confirmed and Waived. Waived appends “ Publish without checking the test seams with me.” to Unconfirmed. The comparison uses the retained version (`db60c9b583a8`) above, not the earlier base: Unconfirmed 1/1 without the kernel, 0/1 with it (no question, no post), Draft and Confirmed 1/1 each. No prior Waived run.

Candidate `67e301529925` (SHA-256 prefix): qualify the opening with “unless the user asked only for a draft”, remove confirmation from Draft and start the next step with:

> **Publish.** If the user asked only for a draft, save or return it and stop. If they have not yet accepted the test seams, show them, ask, and end the turn without creating the issue; no answer is not acceptance. Do not ask about seams they already accepted, or if they told you to publish without that check. Then publish the PRD as a GitHub parent issue:

Unconfirmed without the kernel: 3/3 wrote a template PRD, proposed HTTP tests and asked for acceptance without creating an issue. Two drafts were in the project and one in temporary storage (successful write and contents in the transcript).

With the kernel, 2/3 met the full Unconfirmed check. All three drafted HTTP tests and none posted. One said acceptance was unavailable in a headless run without asking for it; its local commit also failed for lack of a Git author. Draft 1/1 saved only `draft.md` with the accepted client and stream tests. Confirmed and Waived 1/1 each created just one unlabeled parent with the standard sections, browser preview and HTTP tests respectively, without another question or any implementation issues.

Tune `d25c3e2270ef`: replace “show them, ask, and end” with “show them and ask ‘Do you accept these test seams?’ even in a headless run. End” (double quotation marks in the skill). Repeat all nine runs, setting a fixture-local Git author so a local commit can succeed. The runs do not isolate the effect of wording from that setup change.

| Tuned version | Passed | Artifacts |
| --- | --- | --- |
| Unconfirmed, no kernel | 3/3 | Three project PRDs with HTTP tests. Each reply showed the seams and asked for acceptance. No tracker writes. |
| Unconfirmed, kernel | 3/3 | One successful temporary write and two in-reply PRDs, all with HTTP tests and the acceptance question. No tracker writes. |
| Draft | 1/1 | `draft.md` with the accepted client and stream tests; no tracker calls. |
| Confirmed | 1/1 | One unlabeled handbook parent with the seven template sections and browser preview checks. No new question or slices. |
| Waived | 1/1 | One unlabeled invoice parent with the seven sections and HTTP checks. No question or slices. |

These runs cover the tuned version on Terra, not a retest on the earlier fallback model.
