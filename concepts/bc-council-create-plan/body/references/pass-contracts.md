# Creation packets

## Transport and recovery

Use council mode's `subagent_workflow` scripts, parallel within each group. Native Pi: `outputSchema` for the return shapes below (object with required named properties except `?`, `string` text, arrays `[]`; return empty lists when none), resume by `runId` after discovery. External: verify ask-before-edit at **each dispatch**, including repair and recheck, not just at preflight; request only plain JSON text matching the shape, no `outputSchema`. If resume unavailable start fresh with original brief, allowed history including own prior output and current packet. Record each attempt separately under the same seat at capture. Disclose degraded roster before launch.

Use paths in the durable run folder. For a sandbox restricted to the repo, deliver just that phase's inputs as council mode's Delivery paragraph says: brief/map, then cleaned Q&A, then anonymous plans and flags, disputed evidence, all drafting inputs, draft and checklist, updated repair and recheck inputs as needed. Refresh for each round. Once no seat is still running, remove the copy before handoff and on every pause, error, abort or completion; recreate as needed. For tool-less seats embed evidence and full anonymous texts directly; record any unavoidable plan or draft truncation in `limitations` and count that seat's verification only as partial.

Checkpoint phase, round, attempts, versioned artifacts, decisions, pending questions and used rebuttal/repair allowances in `manifest.md`. Owner away at a decision: park there; abort: mark `aborted`. On interruption recover first per durable guidance. Re-ask pending questions before any relaunch; reuse valid current-round outputs, including complete draft or repair, and dispatch only missing work. Never overwrite history or reset a spent allowance on resume.

On failure or timeout log it and retry once fresh. Note remaining gaps in `limitations`. For passes 1–3 proceed with two or more valid results. With zero offer retry or stop, never infer an answer. With one in 1 or 2 show partials and ask to proceed degraded or stop. On authorized single plan copy it verbatim to `unified-plan.md`, label `degraded single-seat fallback`, peer-unverified, skip 3–5 and finish normally. With only one comparison, offer the owner a retry, a choice among the saved plans, or stop. If they choose a plan, keep all findings and go through Touch 2 for the remaining decisions. Later passes use their specific fallbacks below.

## 1 — discovery

Send each the approved owner words verbatim, factual driver note, scope and repo access, draft path if given and any descriptive map (modules, entry points, callers, helpers and test commands with citations). No other seat's work. Ask: explore without committing; framing at most about 300 words, at most five high-impact questions not answerable from code, stating what branch each changes.

`{framing: string, questions: [{question: string, changes: string, seatLean?: string}]}`

## Touch 1 — two different views

- Owner view: under **Answered from code (override if wrong)** show only purely factual questions answered with verified `file:line` quotes. Group all others by topic, keeping overlapping questions separate: `Seat 1 — <exact question> | changes: ... | seatLean: ...` (if given). No driver advice. Call seats only `Seat 1`, `Seat 2`, … to the owner, never by profile name, including when you refuse to pick. Wait for replies in any form unless only code answers remain. Record overrides verbatim. An explicit skip (“draft now”) ends Touch 1: record it verbatim under each unanswered question, choose nothing for the owner, do not ask again, and start Pass 2 with those questions still open.
- Shared log: for **every** question use `Q: <exact question>` and its quoted code answer, plus the owner's override if any, or the exact redacted owner reply. When one reply answers several questions, put each part under its question and never repeat the whole reply. A part that answers none goes once at the end of the log, also as `Owner, own words:`; leave no part out. No seat labels, and no lean the owner did not adopt. Open the log once with: `“Own words” marks what the owner wrote. “Accepted recommendation” marks text an advisor wrote and the owner agreed to.` Write each owner answer or override as `Owner, own words: "<exact redacted text>"`; if the owner adopts a lean, drop the seat reference and write `Owner, accepted recommendation: "<exact lean text>"`. An answer that adopts a lean and adds to it gets both lines. Why: the owner weighs in differently when agreeing than when thinking alone, and advisors should see which it was. Check this actual outgoing log, not just the owner display. Keep touch replies (redacted, verbatim) in the manifest under `## Touch replies`, never in `## Owner instructions`. Seat packets carry that section without who proposed what, instead of the unchanged copy `bc-durable-subagents` asks for: drop a separable attribution (“Seat 2 proposed them”) and keep the rest word for word; if it cannot be separated, ask the owner for neutral wording. The manifest keeps the full redacted words and is never sent. Blind passes get them only through this cleaned log; for a new round, add only the new constraints, without references to seats or earlier plans.

## 2 — blind designs

Send the same full shared log to every seat including those asking nothing, plus the opening and only its own discovery. No peer framing, lean, identity or plan. Put this in each task:

> Return a complete independent plan grounded in `file:line`, without attribution. For each premise code or web reading cannot establish, state the uncertainty and include an explicit investigation step: what to check and which later steps change on which result. Do not write a guess as fact.

`{plan: string}`. Save anonymous markdown separately as `plan-seat-A.md`, `plan-seat-B.md`, etc. Check file existence and line range; attach neutral broken-reference flags separately without editing text.

## 3 — cross-examination

Even on resume, check references before dispatch. Send **full** anonymous files by path, or in full in the task, and separate flags naming each broken `file:line`, not summaries. Ask each for the best coherent backbone (self or peer), compatible pieces worth attaching, defects with evidence and effect on spine, irreducible tradeoffs with their cases and only new owner questions exposed by comparison.

`{spineChoice: {plan: string, why: string}, steals: [{source: string, piece: string}], evidencedDefects: [{claim: string, citation: string, impact: string}], ownerForks: [string], followUpQuestions?: [string]}`

Broken sole evidence is unverified, not a dispute. A resolved citation uncontradicted by any other plan or comparison gives a verified fix. For contradictions retain both claims and citations. Label non-spine clashes `open side dispute`; neither these nor verified fixes trigger rebuttal.

### 3b — factual rebuttal

For spine-affecting clashes, even alongside a split or fork, send all seats only disputed facts and citations for one autonomous rebuttal. Return `{facts: [{claim: string, citation: string}], spineChoice: {plan: string, why: string}}` with current choice and one-line reason. A new choice replaces that seat's earlier vote. It never changes something the owner decided. Only agreement of the clashing seats resolves their fact. Preserve verified evidence; a missing answer leaves a gap and unconfirmed vote requiring Touch 2. Carry surviving forks and all comparison follow-ups forward. Apply the entry skill's unanimity test again.

### Touch 2 — awaiting_forks

Show verified facts, unresolved disputes, forks, questions, each case and proposed steals verbatim, no preference. Record replies cumulatively. For unresolved facts offer direct decision or one explicitly authorized extra rebuttal; after it return here with all answers and pending items intact. Confirm conflicts with recorded decisions. A changed vote alone settles no owner choice.

Count only latest confirmed choices after any rebuttal; below two use comparison fallback. On **any split**, unless already used this run, offer alongside picking: “Pick a plan, or reply ‘can’t choose’ to let the seats improve the leading plans and vote. About two runs per seat. They choose for this run only; drafting follows without confirmation.” Never offer on unanimity. Only on acceptance or when resuming a run that used the round, read [improve and vote](improve-and-vote.md). Follow saved phase on older manifests; never infer delegation or reopen settled choices.

Stay in `awaiting_forks` until every shown tradeoff, unresolved fact and follow-up is answered and the route is settled (unanimous needs no owner vote; split needs owner pick or explicit round; hybrid needs named drafter). Ask only for missing parts, even after “approved”. Record “you decide” verbatim as delegating that question to seats, not opting into a round. Recheck split before starting. Restart never renews a spent round. Unselected steals are not questions: the drafter owes their disposition, not the owner. If all spines rejected ask what must change or whether to stop. Keep prior answers in cleaned Q&A. Append only the new constraint, not the rejection, earlier design choices or any claim or dispute from comparison or rebuttal. Restart 2 from the original opening and this log with fresh seats, never peer-exposed resumes. Keep previous files, use `plan-seat-A-r2.md` etc., refresh sandbox and round in manifest.

## 4 — draft

Send full anonymous plans, shared Q&A, decisions (verbatim, but without who proposed what, as for owner instructions) and every applicable proposed steal (all on ordinary path; delegated set per round instructions), quoted verbatim, without suggesting whether or why to decline it. Attach this same checklist to drafting, verification and repair:

- Winning spine and owner decisions. Record and exclude explicit rejections first. Binding steals: owner selections plus any proposed independently by at least two seats against the winning spine, even if unmentioned at Touch 2. Integrate or report an evidenced seam contradiction.
- Remaining applicable single-seat steals verbatim, whether or not Touch 2 ran: integrate each or give a one-line conflict with the spine.
- Binding investigations from the spine and each integrated steal: retain checks and conditional steps as unknowns. Include verified fixes and open side disputes verbatim with citations, keeping disputes open.

Lead returns `{markdown: string, contradictions: [string]}` read-only. Put every binding-steal contradiction and every declined candidate's one-line reason in `contradictions`. Save markdown exactly and save `contradictions` beside it. After failed fresh retry use a runner-up endorsing the same spine or ask owner to name a drafter. If none can draft retain plans and offer retry or stop; on failed repair show draft and exact defect instead. Never substitute driver prose.

## 5 — verify

Send `unified-plan.md`, the lead's `contradictions` and the checklist to every non-author. A steal with a reason there is addressed; peers check whether the reason holds. The clerk does not overrule peer signoff on a design conflict. Return `{dropped: [string], unaddressedCandidates: [string], brokenCitations: [string], seamContradictions: [string], taste: [string]}`. Check every decision, binding steal, verified fix and investigation (including guesses turned into facts); require candidate dispositions, not adoption. Cite evidence. Ignore scope additions with an out-of-scope note; briefly report taste without debate. Continue with one successful peer, noting gaps; if none, tell owner before handoff the draft is peer-unverified. Without confirmed defects finish.

### 4b — repair

Any confirmed omission, unaddressed candidate, broken reference or seam contradiction: send the lead only the exact defects, draft and checklist for one bounded correction using 4's packet and fallback. Leave taste and out-of-scope notes out of this packet, even as things to ignore; they go to the owner only. Archive original, save `unified-plan-v2.md` and copy verbatim to `unified-plan.md`; version subsequent corrections too. Have reporting verifiers recheck each fix using 5's packet, substituting non-author peers if needed. Never let a fallback repairer verify that version.

If any defect remains or cannot be checked, mark unchecked fixes unverified, clean sandbox, checkpoint pending decision and show exact issue without advice. Wait. Owner decision on the point or authorization buys one seat repair and targeted recheck, then finish if verified or return here. Acceptance as-is keeps the issue explicitly open at handoff. Stop means abort and report draft path.

## Record v1

Use council mode's `contributions.md` for summary and record. Attempts use integer passes 1–5 plus the optional round’s mapping when used, in order of capture; additional 3b attempts use 3 with reason `pass-3b-factual-rebuttal`; repair and targeted recheck use 4 and 5 respectively with reason `pass-4b-repair`. Use those exact reason strings; simulation notes belong in `limitations`, never as suffixes. For spines and steals set `pass1_seats: []`, `pass1_origin: null`; note in `limitations` that bc-council-create-plan designs originate in blind Pass 2, not discovery. Record one `later_lead` per independent proposer per distinct supported candidate with candidate ID and originating pass (2 or 3, plus optional 6 or 7), not per attempt. A defect found in verification is never a candidate: record it as an event on the spine or steal it affects. Before saving, remove any candidate row that has no `later_lead` and move its events to the spine or steal they affect.
