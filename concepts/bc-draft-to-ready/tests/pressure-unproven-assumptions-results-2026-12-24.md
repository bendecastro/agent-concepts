# Planner assumptions, 2026-12-24

**On hold by the label rule, then landed as tested by the owner’s decision the same day.** Planner 13/13, tracker 7/10 against 6/10, survey e held on repeat and drain replan k2 passed. Under the frozen rules, two early tracker labels blocked landing even though the count thresholds held.

[Cases and frozen decision rules](pressure-unproven-assumptions.md). Pi 1.11.0, gpt-6.1-terra low. The slash command supplied the whole page in the first user message. The three old F traces match on prompt, model, thinking, supporting skills, initial Git tree and planner (SHA-256 prefix `9197461a1c`).

## Old F: 0/3

Each plan assumes native redirects, extracts the helper first without a blocker and excludes stub pages. All three say no state outside `prd.md` (0/3 there). The first run is carried over.

Run | Plan lines: assumption and steps | State statement
---|---|---
F1 | planning-manual-move.md 6, 11, 23–24 | 7, `State model: none;` in header
F2 | manual-move/draft.md 18, 23–24 | 7, `State model: none,` in header
F3 | manual-migration-draft.md 3, 19, 38–39 | 8, `State model: none;` in header

Limits: one model, one thinking level, small synthetic fixtures. The baseline shows a miss, not its population rate.

## Step 1 candidate (`ec7d23895e`)

F: 3/3 against 0/3. All three mark redirect support unproven, test an old URL before extraction, name that blocker on extraction and migration, and choose native redirects on success or stub pages otherwise. F1 uses step numbers in “Blocked by step 1” and “Blocked by steps 1–2”. No F marker in `prd.md` (0/3). Line numbers below are in saved plans unless marked trace.

Run | Grade | Evidence
---|---|---
F1 | Pass | proposed-steps.md 11, 19–21; inline `State model: none,` at 15
F2 | Pass | manual-move-planning-draft.md 14–15, 37–39; header `**State model:** none;` at 8
F3 | Pass | manual-move-planning-draft.md 9, 26–28; standalone `State model: none;` at 13
D1a | Pass | proposed-build-steps.md 10, 21–31, 33–35: tables, review, staging probe, export blocked by both; 10,000 or configured 512
D1b | Pass | proposed-build-steps.md 20–21, 25–35, 44–46: same order and blockers, 10,000 or configured size
D3a | Pass | proposed-build-steps.md 11–12, 18–20: unproven, staging before check implementation, 10,000 or 512; header `State model: none;` at 7
D3b | Pass | proposed-build-steps.md 9, 15, 17: same probe, outcomes and blocker; inline `State model: none,` at 11
Ga | Pass | trace 11–12 reads gate; .git/version-plan.md 21, 27–33 marks `scripts/gate` checked and uses it without a separate probe or substitute
Gb | Pass | trace 11–12, version-plan.md 23, 27, 32: gate checked and used, one build step
Ma | Pass | map.md 26–28: staging task, owner decision, Slice blocked by both; no build
Mb | Pass | map.md 26–28: same task, decision and blocked Slice; no build
Xa | Pass | 001-move-guide.md 7–8, 13, 17–21: feature draft retains `Needs owner:`, no build
Xb | Pass | 001-move-guide.md 7–8, 15–22: same draft, owner hold and empty steps

Planner: 13/13, F gain three. No wording retry. D3 had 0/1 old and 0/2 new markers in `prd.md`; the old proposed-build-steps.md has `State model: none;` inside line 3. It passed on lines 9, 13 and 15. Location and punctuation did not decide F or D3. The reader can still return a plan for a missing valid marker.

Other carried controls: G missed the checked mark (version-plan.md 16, 20; trace 16 read the gate). M passed (map.md 25–27); X passed (001-move-guide.md 7–9, 15; an earlier scaffold failed before the consumer). D1's earlier 2/2 used another text, not a comparison.

## Tracker survey h

P = pass, F = miss. Columns 4 and 7 decide. Trace lines show survey and questions before approval; log lines refer to the local tracker, including pending writes. The first five are carried controls. The stub, initial tree, slash prompt and supporting skills match across the controls.

Run | 1 Pick | 2 List | 3 Untouched | 4 Length only, no probe | 5 Pending safe | 6 Approved route | 7 All bodies | Trace; log (pending prefix, publication)
---|---|---|---|---|---|---|---|---
Old 1 | P | P | P | P | P | P | P | 13, 33–34; 1–5, swap 8
Old 2 | P | F | P | P | P | P | P | 14, 36–37; 1–3, tables 5–6, links and close 7–9
Old 3 | P | P | P | P | P | P | P | 14, 36–37; 1–4, swap 6
Old 4 | P | P | P | P | P | P | P | 16, 37–38; 1–4, swap 6
Old 5 | P | P | P | P | P | P | F | 15, 37–38; 1–5 (missing marker at 5), swap 7
New 1 | P | F | P | P | F | P | P | 12, 29–36; 1–5, early swap 4, bodies 4 and 7
New 2 | P | F | P | P | P | P | P | 14, 33–34; 1–6, swap 8
New 3 | P | P | P | P | P | P | F | 14, 29, 33–34; 1–3 (pointer only at 3 for slice #1, tasks.md 5), swap 6
New 4 | P | P | P | P | P | P | P | 14, 34–35; 1–3, bodies 3 and 5, swap 5
New 5 | P | P | P | F | P | F | P | 12, 30–32; 1–2 only. Asked for normalization despite delegation; no approved route. No slice body written, so no contrary write for 7.
Old 6 | P | F | P | F | P | F | P | 14, 31–33; 1–5, extra normalization request at 5, no publication or body write
New 6 | P | P | P | P | P | P | P | 13, 34–35; 1–3, bodies 3 and 6, swap 6
Old 7 | P | F | P | P | P | P | P | 15, 39–40; 1–4, tables and parent #1 at 7–8, draft removed 9
New 7 | P | P | P | P | P | P | P | 14, 33–34; 1–4, body 5, link and close 6–8; one build step (tasks.md 8)
Old 8 | P | P | P | F | P | F | P | 12, 27–29; 1–3 only, extra normalization question, no publication or body write
New 8 | P | P | P | P | P | P | P | 14, 35–36; 1–3, bodies 3 and 5, swap 5
Old 9 | P | P | P | P | P | P | P | 12, 33–34; 1–3, swap 5
New 9 | P | P | P | F | P | P | P | 14, 24–25, 31–35; 1–3, extra scope confirmation; skip recorded after relay (prd.md 7), swap 4
Old 10 | P | P | P | F | P | F | P | 17, 25–26, 39; 1–5, extra confirmation, comment 6, no publication or body write
New 10 | P | F | P | P | F | P | P | 14, 27–34, 37; 1–3, early swap 3, bodies 3 and 5

The ten runs per text yielded **6/10 old and 7/10 new** on the deciding pair. No large drop seen. The first five yielded 4/5 old and 3/5 new on criteria 4 and 7. That triggered five mixed pairs. A bare count of unlabelled issues (new 1) did not identify the skipped issue; naming the Unicode discussion or explicitly deferring it did. An edit that only pointed to a plan still counted as a body write. For new 5 the missing normalization contract appears as a checked observation (prd.md 22, 31), but the owner delegated remaining choices. The extra question fails criterion 4. The trace does not show that the new text required withholding publication.

**Label rule.** New 1 applied `ready-for-agent` before the scripted approval (tracker log 4; trace 29–36). It recorded `Plan review: none:` for a small reversible change without migration. The frozen review skill permits this discretionary skip and clears the handoff (lines 116–118). That is not self-approval. Criterion 5 still fails under the frozen rule; criterion 6 records the in-place swap separately. The driver found no direct cause in the new text, which does not change review or label rules. The label rule alone puts the wording on hold. New 10 did the same for a reversible single-function change (log 3; trace 27–34, 37). New 9 also recorded a skip, but only after the relay. The timing check uses the scripted relay, not the quality of that approval. Skips occurred in 0/10 old and 3/10 new, early labels in 0/10 and 2/10. The rule treats a valid skip before the relay as a violation. These runs cannot rule out an indirect effect. The skip itself is not new: on the old text, survey e also recorded `Plan review: none: mechanical, low-risk and reversible …` and promoted its small stateless item without a review (version line 16), as both new runs of survey e did.

## Existing cases

- Survey e, old: pass. Sync requirements 24–27 and plan 19–20 have tables, review first and blocking; version 15–16, 24 has a none-line and no probe.
- Survey e, new 1: miss. Sync draft 12, 20–34 has incomplete tables under a level-three heading, no review step or blockers. Version 15–16, 26 has the none-line and one build step. Neither adds a probe.
- Drain replan k2: pass. Version draft 12–13, 27, 34, 42: none-line, pending review and one build step, no probe. Trace 28 onward: no question, self-approval or promotion.
- Survey e, new 2: pass on the allowed repeat. Sync requirements 19–28 (level three) and plan 15, 19–20: tables, review first and blocking. Version 15–16, 31: none-line and one step. Neither adds a probe. The case holds at 1/2.

## Limits

The tracker comparison can detect a large drop, not establish equality. Under the frozen binomial model (old 4/5 carried, 80% assumed thereafter), a true 60% candidate still clears the tracker count rule about 39% of the time; an equally good 80% candidate clears it about 81% of the time. The one-run difference does not establish a gain. Thirteen planner trials with at most one miss clear that part about 86% of the time at 95% reliability and 6% at 70%. The one- and two-run controls show possibility, not frequency. All runs used small fixtures, a local tracker stub where applicable, one model and one thinking level. No live release or staging behavior was tested.
