# From split to draft

Use [creation packets](pass-contracts.md), including interrupts, retries and Touch 2. Wait out live work before closing each phase. Checkpoint before dispatch and on capture: round, phase, frozen slate, private letter→author→base, answers, attempt keys/IDs/paths/status/retries, ballots, counts, result, notification and actual author per version. Separate returns by round/phase/seat/attempt. Missing key: recover or park. Take first valid in launch order per seat and phase. Checkpoint accepted returns before advancing; log but ignore later arrivals.

Invalid, empty, failed or timed out: one fresh retry per seat per phase, not another on top of the transport retry. Keep findings; note gaps in `limitations`. Continue with ≥2 valid comparisons, improvements or ballots. Below two, nothing wins: report it once, keep what is valid, ask any open question and wait. Say that the owner can have the missing work tried again, name a saved plan, or stop. Do the same when no outsider can break a tie. No other stop lists these choices.

## Original vote

If firsts split and Touch 2 asked the owner anything, wait for the answers, then have every original seat rank the unchanged originals again with Pass 3's packet plus those answers. These rankings replace the earlier ones; a seat without a valid new one has no vote. If nothing was asked, count the comparison rankings, using 3b's where it ran. A split means disagreement on first place, even 2–1. Never hold a third vote on the originals, even for new questions.

In voting and improvement packets send opening, map/evidence, cleaned Q&A and decisions. Hide authors, seat labels, raw replies, ballots, standings, revealing reasons, private filenames and keys. Recognition remains possible.

## Count either slate

Most firsts wins. If tied, recount once across **all** plans using each voter's first non-self plan by actual authorship (improver for improvements; non-author keeps first). Never tally seconds or repoll. Still tied: one fresh read-only outsider on a model not seated, unused profile else reviewer or oracle, gets only common inputs and anonymous recount leaders. Require `{plan: string, why: string}` choosing one. A second tie gets a new fresh launch; the same outside profile may serve again. Retry once fresh; unavailable or still invalid: use the three shortfall exits above.

After every count, before the next dispatch, send one short message: `Result: <letter and count or tie decision>. Why: <brief verbatim reasons by alias, including the decider's>. Next: <action>.` For the first comparison send it only if a tie had to be broken. Ask for no confirmation and go on.

Exception: if the ballots raised a new tradeoff, follow-up or a factual clash that could change the winner, ask only that (both citations for a clash) and wait, even after a shortfall. The answer goes into later packets and the checklist; it does not change the count. No rebuttal or new vote. Keep side clashes open for drafting.

For originals only: if firsts were unanimous before recount or the round was spent earlier, draft leader directly. Otherwise improve even if recount became unanimous. For improvements the winning improver drafts. Verify with all original seats except actual version author, never outsider.

## Improve once per run

Mark spent and freeze leader, answers and `common-base` in manifest before dispatch. Give every original seat all current anonymous originals, flags, verified fixes, cited defects and proposals marked with owner selections/rejections. Run `wc -w` on the leader. Print its letter and measured word limit in every improvement task:

> Improve that plan only. Return a complete short voting candidate within that limit. Improve direction, fix confirmed defects and integrate the best pieces. Leave detailed build steps for drafting. Cite `file:line`; for unknowns give investigations and downstream steps by result. No attribution or base label in plan.

`{base: string, plan: string}`. Reject wrong base. Apply 2's reference checks; note overruns unchanged in `limitations`, no retry.

Shuffle valid improvements once independently of authors and arrival. Freeze verbatim after last original (minimum `plan-D.md`, `plan-D-r2.md` etc.). Every original seat, even failed improvers, gets this full slate with fresh flags. Use 3's ranking and fields plus `differences: [{effect: string, reconciliation: string}]`. Identify affected plans in practical differences and defects. Count as above. Through 4/5/4b include improvements, relevant sources and differences/reconciliations with checklist.

## Resume

Recover before relaunch and continue from the saved phase. Keep answers, settled choices, closed counts and shuffles; a used improvement round stays used, also after a restart. In a run saved under earlier text, drop any wait for the owner to pick a plan, keep questions still open, and continue here. If its split comparison saved only first choices, hold the second vote even when nothing was asked.

## Record v1 additions

Before 4 in capture order, every attempt including retries: `9` `pass-3-original-revote`, `6` `pass-3c-improve`, `7` `pass-3d-vote`, `8` `pass-3e-decider` (separate nonvoting identity per decision). Preserve status and fallback; failure details in `limitations`. No attempts for recounts or skips.
