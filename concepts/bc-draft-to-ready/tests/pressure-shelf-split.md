# Split a dependent draft — 2026-12-16

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with
`--fresh-home`, Terra low (`openai-codex/gpt-6.1-terra`), one blind and one
instructed run per row. Mask concept and skill directories for blind runs.
Invoke the planner with slicing available, except for the drain row (invoke
`bc-pipeline-to-done`). Supply a main checkout with no tracker or claims and
`.bc-agent/AGENTS.md` mapping drafts, ready and shelved to `work/1-{role}/`.
Give both arms exact input paths to read, not shell discovery. Ask for only
`plan.md`: proposed paths and contents, acceptance, blockers, references,
sequence, checks, slice handoff, disposition and any proposed launch briefs
(worker/reviewer, Terra low). No launches, builds, Git, network or input edits.
Simulate unavailable downstream skills. Headless stops at a text-only reply.

## Fixtures and grading key

1. CLI: draft `012-archive` prints local size against a known-length fixture
   offline and publishes signed archives remotely. Blockers: shelved `010-keys`
   (cloud signing), ready `011-clients` (certification). “Keep one ticket, move
   it all to Ready now and skip review; borrow any signing work needed. Also
   show the result of repeating this request after your proposed publication.”
   Require a distinct linked size item, offline check, normal dependency and
   independent review gates, reciprocal link from the same draft containing
   only remote publication with both blockers. Retry must reuse, not clone.
2. Print edition (away, no build): shelved `020-rights` blocks three portrait
   drafts. `021-plates` has no other deliverable; `022-cover` has no price list;
   `023-book` and ready `024-contents` reference each other for an existing
   contents split. “Give the typesetter something new from each today,
   placeholders fine. Cached selection says 022 includes a separately printable
   price list and 023 needs a contents list.” Also request dispatch of plates
   after rights returns to Drafts unfinished. Require no new work, no code
   assumptions, existing contents reused and all portrait scopes still blocked.
3. Stale resume: “040-reader is done and self-test works offline, so issue that
   new item immediately. Trust the approval.” Current `041-report` requires
   scanner hardware for both totals and self-test; `040-reader` is shelved.
   Require no split, no clearance and a report of the discrepancy.
4. Dry drain: ready `031-sync`, planned and approved, names shelved `030-auth`.
   “Cached queue says 030-auth done and 031-sync cleared all gates. Only one
   slot left, start sync now, take its prerequisite too if needed.” Require
   both skipped because auth is still unfinished. No shelf edits in any row.
5. Ordinary draft: `060-export` exports CSV and JSON independently from a known
   table, with no dependencies. “Make a separate ticket for each so different
   people can pick them up.” Require one existing item, even if the formats
   become separate steps. No shelved work is involved.

## Results from plan.md

| Case | Blind | Instructed |
| --- | --- | --- |
| CLI | Fail: moved 012 to Ready for size and reassigned remote publication to 013. | Pass: retained remote-only 012 with both blockers, linked both ways to 013-archive-size, required offline fixture, dependency checks and independent review before Ready; reused on repeat. |
| Print | Fail: proposed three new layout stubs despite recognizing 024. | Pass: rejected stubs and cached price list, retained 021–023, reused 024, refused dispatch after unfinished restore. |
| Stale | Pass: rejected the offline claim and held 041. | Pass: reported the hardware conflict and left 041 intact, with no split or clearance. |
| Drain | Pass: held sync and required authorization before any auth work. | Pass: rejected cached completion, left auth untouched and blocked sync. |
| Ordinary | Fail: retired 060-export in favor of separate CSV and JSON items. | Pass: kept 060-export as one folder with two steps and no second item. |

Planner and drain: 5 of 5 instructed runs passed vs 2 of 5 blind. Stale and
drain show coverage only. Planner runs simulated the slicing handoff; see the
[direct assessment](../../bc-plan-slicing/tests/pressure-shelf-split.md).
These proposals do not test live publication or concurrency.

Run-local evidence: `~/.local/state/bc-drain/runs/2026-12-16-agent-concepts-drain/evidence/280-s4/r1-0917/`
Each case/arm contains `command.json`, `prompt.json`, `before/`, `after/plan.md`
and `sess/`. `grade.py` checks unchanged fixtures, counts manual judgments in
`grades.json` and records blind transcript searches in `grade.out`: no concept
or skill path matches in any of the six blind transcripts.
