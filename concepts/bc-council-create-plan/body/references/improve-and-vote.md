# Delegated split → one spine, lead and checklist for 4

Use [creation transport, recovery and Touch 2](pass-contracts.md). Once answers are complete and the split stands, mark delegation used **before** dispatch. Freeze first counts (latest confirmed choice per seat), eligible letters and cleaned answers.

## Clerk only

Checkpoint `manifest.md` before dispatch and on capture: design round, phase, exact redacted replies and pending decisions, attempts (key, ID, path, status, retry spent), counts, private letters → improvers → bases, ballots, decision route/result and actual drafter per version. Separate private returns by round/phase/seat/attempt. Missing key: recover or park.

Freeze each outgoing slate. Wait for live work. Take first valid per seat in launch order within phase and round. Failure, timeout or invalid: one fresh retry per seat per phase. Close by checkpointing accepted plans before voting and ballots before counting. Log but ignore late returns; never rebuild from directory order. Below two plans or ballots, nothing wins: offer saved originals (ordinary steals), improvements, hybrid with named drafter, reject all or stop; only at zero also offer to retry that phase.

At other owner stops accept those choices but do not list them. Act on a stop or new restriction at once. Log other incoming changes for next packet and checklist without relaunch; explicit pick ends the round. Silence parks only at decisions.

## 3c — improve

In every 3c–3e packet send common opening, map/evidence, cleaned Q&A and decisions (exact redacted clauses; obtain neutral wording if inseparable). Never send attribution, seat names, raw replies, ballots, standings, revealing reasons, private filenames or base map. Recognition remains possible.

Give every original seat all current anonymous originals and flags, unattributed verified fixes, cited defects and proposals marked with owner selections/rejections. Run `wc -w` on the originals now. Print each eligible letter (any confirmed support) and its measured number alphabetically in every initial task, then include:

> Choose any eligible base, even your own. Return a complete short candidate for voting, no longer than that base. Improve direction, fix confirmed defects and incorporate the best pieces. Leave detailed build steps for final drafting. Ground in `file:line`; for each unknown specify an investigation and how each result changes later steps. No attribution or base label in plan.

Return only `{base: string, plan: string}`. Reject empty or ineligible returns. Apply Pass 2 reference checks. Note overruns in `limitations`; keep unchanged without retry. Unchosen originals drop even if everyone chose one base.

## 3d — vote

Shuffle valid improvements once independently of seat, arrival and base. Freeze verbatim anonymous files after last original (minimum `plan-D.md`; round two `plan-D-r2.md`, likewise throughout). Give **every original seat**, including failed improvers, the entire new slate with fresh flags. Never count truncated slates.

> Rank every letter once, best first with reasons, same standard for all including yourself; self-first allowed. Identify affected plans in practical differences and defects. Target additions at their beneficiary.

`{ranking: [{plan: string, why: string}], differences: [{effect: string, reconciliation: string}], steals: [{target: string, source: string, piece: string}], evidencedDefects, ownerForks, followUpQuestions?}` (last three as 3). Invalid ranking invalidates ballot.

Most firsts wins. If tied, recount once across **all** candidates: each ballot's first plan not written by that voter (non-author keeps first). Never count seconds or repoll.

Before acting even with one ballot, ask only outstanding tradeoffs, follow-ups and winner-changing factual clashes (both citations, ruling and affected choice). Keep other clashes open for drafting. Apply explicit resolution, otherwise preserve count or pending choice. No rebuttal or revote.

## Still tied

Link recount leaders only; show practical differences and reasons verbatim by seat alias without advice. Wait. Only explicit inability to choose selects the base with most support in the original comparison. If multiple leaders remain (even on one base):

**3e:** one fresh read-only non-author outside council, unused profile else reviewer or oracle, never forked. Send anonymous remaining finalists and common inputs; require `{plan: string, why: string}` choosing one. Retry failure once fresh; unavailable or still invalid → park for owner choice or stop.

## Return to 4

Report result and basis; draft immediately with winning improver. After failed fresh retry substitute another seat that backed the winner in the last vote count in seat order, otherwise ask owner. Verify with original seats except actual version author, never decider.

Keep the same checklist through 5 and 4b. Send all anonymous improvements, relevant sources, vote differences/reconciliations and ordinary checklist through verification and repair. Exclude rejections first. Bind owner selections from either stage and matching pieces targeting winner from two distinct valid voters. Other vote proposals targeting winner need integration or conflict reason. Earlier proposals alone confer neither obligation nor credit.

## Record v1 additions

In capture order before 4, every attempt including retries uses exact pass/reason: `6` `pass-3c-improve`, `7` `pass-3d-vote`, `8` `pass-3e-decider` (separate nonvoting seat). Number within seat/pass; keep status and fallback, failure details in `limitations`. No recount or skipped attempts. Apply later-lead rules to distinct supported plans in 6 and steals in 7 with actual pass; match existing candidates first, credit refinements there. Before saving, keep only the earliest `later_lead` per (seat, candidate), even across passes. No new lead for repetition, vote, difference, defect or tie decision alone.
