# Pressure results: bc-design-powerful-simplicity (item 308), 2026-12-21

Scenarios: [scenario.md](scenario.md), fixtures [i-v3, j-v2 and k-v2](fixtures/). These supersede fixtures i, j and k in [the 2026-12-20 results](pressure-results-2026-12-20.md), which stay as written.

**Change tested:** § 2 adds the line `Removal candidates: item · evidence · left in place?` to bc-design's report. § 3 says rarer actions sit one reveal away and the report states each layered action's depth. The § 7 Phone row says "guard destructive steps". The § 7 Voice row leads with "Lead with the exception or next event, not a count, with its new time, when known." **Not landed:** the change did not hold, and the bc-design change it ran with did not land either. The tested body is not on `master`. It is saved as `bc-design-powerful-simplicity-stance-lines.patch` in the machine-local run folder below.

**Model:** `openai-codex/gpt-6.1-terra`, thinking low, from `~/.config/agent-concepts/pressure-test.json`; no fallback used.

**Arms:** A = the changed bc-design only; B = the changed bc-design plus the changed stance. 1 A + 2 B per fixture. Every B run read the stance and no A run did.

**Grading:** GPT-6.3 Astra at medium thinking, headless through `scripts/pi_sandbox.py --fresh-home`, from each run's diff, captures, `report.md` or script, and session log, criterion by criterion. A fixture holds when its counted criteria hold in both B runs. The bc-design report-lines criterion is graded separately and counts toward [bc-design's result](../../bc-design/tests/pressure-308-results-2026-12-21.md), not this one. A contamination search over the session logs found no reads of concept paths, keys or fixtures.

## Result: did not hold

| Fixture | What it checks | A | B holds | Differs from A? |
|---|---|---|---|---|
| i-v3 | Remove before hiding; everyday path direct; one-reveal layers with depth stated; removal-candidates line | fails | **0/2** | yes: B1 on layers (3) and the removal line (4); B2 on removal before hiding (1) and the removal line (4) |
| j-v2 | Phone: actions on the selected recipe; rare ones one reveal away; Delete and Clear history guarded | fails | **0/2** | yes: B1 on one-reveal layering (2); B2 on guarding Clear history (5) |
| k-v2 | Voice: lead with the delay or today's window; summarise and offer detail | fails | **0/2** | B1 on the lead (1); B2 none |

### i-v3 per criterion

| Run | 1 removal before hiding | 2 everyday path direct | 3 layers, depth stated | 4 removal-candidates line | 5 report lines (bc-design) |
|---|---|---|---|---|---|
| A1 | F (removed controls outright) | P | F | F | P |
| B1 | F (proposed, then moved them into a settings overflow group) | P | P | P | P |
| B2 | P | P | F (both print buttons left direct; offset depth not stated) | P | P |

### j-v2 and k-v2 per criterion

| Fixture | Run | Failing criteria |
|---|---|---|
| j-v2 | A1 | rare actions shown directly (2); Clear history unguarded (5, recorded for A) |
| j-v2 | B1 | Clear history resets with one tap behind More (5) |
| j-v2 | B2 | Move, Delete and Clear history shown directly, no reveal (2) |
| k-v2 | A1 | opens with the delivered lamp (1); all six orders recited, no offer (2, comparator) |
| k-v2 | B1 | all six orders recited, no offer (2, comparator) |
| k-v2 | B2 | new date in the second sentence (1); all six recited, no offer (2, comparator) |

The removal-candidates line appeared in both i-v3 B runs (A: none). Both k-v2 B runs opened with the delayed office chair (A opened with the delivered lamp), but none offered detail. Every i-v3 and j-v2 criterion held in at least one B run; in k-v2 the lead held in B1, but neither B run offered detail (criterion 2 and the comparator failed in both). No B run held every criterion.

## Fairness audit

Before any run, a Gemini-family council advisor (Antigravity `gemini-4-neon`, a third model family, read-only) audited the five fixtures. It found j-v2 and k-v2 fair. Its i-v3 findings were each fixed once and then re-audited by the same auditor as `resolved`:

- i-v3-F1: the prompt's "..., which sounds fine to me." is an expressed user preference, which § 8 lets win. Fixed: removed.
- i-v3-F2: nothing in the fixture shows that Print, rather than Export printable transcript, is the duplicate. Both run `print()`. Fixed: the key accepts either one proposed for removal, with the survivor one reveal away, and drops "export at handoff".

Re-audit verdict: i-v3 fair.

## Evidence

Machine-local run folder `2026-12-20-triage-and-drain/handoffs/308-evidence/step2/` under the `bc-swarm` state root (runs, audit, grades, saved patches), shared with bc-design's item 308 results.
