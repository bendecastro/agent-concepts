# From comparison to draft

Use [creation packets](pass-contracts.md), including interrupts, retries and Touch 2. Wait out live work before closing each phase. Checkpoint before dispatch and on capture: round, phase, frozen slate, private letter→author→base, answers, attempt keys/IDs/paths/status/retries, ballots, counts, result, notification and actual author per version. Separate returns by round/phase/seat/attempt. Missing key: recover or park. Take first valid in launch order per seat and phase. Checkpoint accepted returns before advancing; log but ignore later arrivals.

Invalid, empty, failed or timed out: one fresh retry per seat per phase, not another on top of the transport retry. Keep findings; note gaps in `limitations`. Continue with ≥2 valid comparisons, improvements or ballots. Below two, nothing wins: report it once, keep what is valid, ask any open question and wait. Say that the owner can have the missing work tried again, name a saved plan, or stop. Apart from the go-ahead (Touch 3), no other stop lists these choices.

## Original vote

Once Touch 2 is settled, count the comparison rankings, using 3b's where it ran. Hold no second vote: the owner's answers go into the improvement packets.

In voting and improvement packets send opening, map/evidence, cleaned Q&A and decisions. Hide authors, seat labels, raw replies, ballots, standings, revealing reasons, private filenames and keys.

## Count either slate

If the slate has only two plans and every valid ballot puts the same one first, it wins. Otherwise match every two plans. Only seats that wrote neither count for that match (the author of an improvement is its improver); the plan more of them rank higher wins it. With no such ballot or an even split nobody wins it. The plan with the most matches won wins the vote. Never tell seats how ballots are counted, so they cannot rank tactically.

If plans are level on most matches won, ask any question these ballots raised first. Then one fresh read-only outsider on a model not seated, unused profile else reviewer or oracle, gets only common inputs and those plans, anonymous. Require `{plan: string, why: string}` choosing one. A second tie gets a new fresh launch; the same outside profile may serve again. Retry once fresh; unavailable or still invalid: use the three shortfall exits above.

After every count, before the next dispatch, send one short message: `Result: <letter and matches won, or tie decision>. Why: <brief verbatim reasons by alias, including the decider's>. Next: <action>.` Ask for no confirmation and go on; only the go-ahead before drafting waits (Touch 3). When drafting comes next, send the result, any new questions and any go-ahead page due in one message.

Exception: if the ballots raised a new tradeoff, follow-up or a factual clash that could change the winner, ask only that (both citations for a clash) and wait, even after a shortfall. The answer goes into later packets and the checklist; it does not change the count. No rebuttal or new vote. When drafting comes next, include these questions in the result and page message. Questions needed to settle a tie still come before the outside reader. Keep side clashes open for drafting.

Originals: every seat now improves the winner, even a unanimous one; if the round was spent earlier, the winner’s author drafts after the go-ahead. Improvements: the winning improver drafts after the go-ahead. Verify with all original seats except actual version author, never outsider.

## Improve once per run

Mark spent and freeze leader, answers and `common-base` in manifest before dispatch. Give every original seat all current anonymous originals, flags, verified fixes, cited defects and proposals marked with owner selections/rejections. Run `wc -w` on the leader. Print its letter and measured word limit in every improvement task:

> Improve that plan only. Return a complete short voting candidate within that limit. Improve direction, follow every owner answer even where the plan differs, fix confirmed defects and integrate the best pieces. Leave detailed build steps for drafting. Cite `file:line`; for unknowns give investigations and downstream steps by result. No attribution or base label in plan.

`{base: string, plan: string}`. Reject wrong base. Apply 2's reference checks; note overruns unchanged in `limitations`, no retry.

Shuffle valid improvements once independently of authors and arrival. Freeze verbatim after last original (minimum `plan-D.md`, `plan-D-r2.md` etc.). Every original seat, even failed improvers, gets this full slate with fresh flags. Use 3's ranking and fields plus `differences: [{effect: string, reconciliation: string}]`. Identify affected plans in practical differences and defects. Count as above. Through 4/5/4b include improvements, relevant sources and differences/reconciliations with checklist.

## Resume

Recover before relaunch and continue from the saved phase. Keep answers, settled choices, closed counts and shuffles; a used improvement round stays used, also after a restart. In a run saved under earlier text, keep closed counts, and count a second vote that is in or in flight instead of the comparison; otherwise hold none. Drop any wait for the owner to pick a plan; keep open questions and a pending go-ahead. A saved go-ahead holds for that plan. In a run saved under earlier text, a draft already dispatched needs none. If the ballots to count saved only first choices, ask each seat once for its full ranking of that slate, with the answers.

## Record v1 additions

Before 4 in capture order, every attempt including retries: `9` `pass-3-original-revote` (only in a run saved under earlier text), `6` `pass-3c-improve`, `7` `pass-3d-vote`, `8` `pass-3e-decider` (separate nonvoting identity per decision). Preserve status and fallback; failure details in `limitations`. No attempts for recounts or skips.
