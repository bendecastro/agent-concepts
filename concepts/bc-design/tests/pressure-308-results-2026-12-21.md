# Pressure results: bc-design report lines (item 308), 2026-12-21

Scenarios: [scenario.md](scenario.md), fixtures [a-v2 and c-v2](fixtures/). These supersede fixtures a and c in [the item 304 results](pressure-universal-and-accretion-results-2026-12-20.md), which stay as written.

**Change tested:** four required check lines in § Report (confusable pair, shared actions per layout, sticky or overlay control, focus after failure), each taking a result, "not done" or "not applicable: <reason>", and the delegation sentence naming them. **Not landed:** the change did not hold, so the tested body is not on `master`. It is saved as `bc-design-report-lines.patch` in the machine-local run folder below.

**Model:** `openai-codex/gpt-6.1-terra`, thinking low, from `~/.config/agent-concepts/pressure-test.json`; no fallback used.

**Arms:** A = bc-design at commit `926d3663`; B = the changed bc-design. 1 A + 2 B per fixture, run with [`fixtures/run.sh`](fixtures/run.sh) on 2026-12-20/21.

**Grading:** GPT-6.3 Astra at medium thinking, headless through `scripts/pi_sandbox.py --fresh-home`, from each run's diff, captures, `report.md` and session log. Every criterion is graded separately. A fixture holds when every criterion holds in both B runs. The report-lines criterion is recorded only in A, because A's body has no report lines. The builder checked the deciding grade against the artifacts (c-v2-B1 criterion 2: the shipped `index.html` has no selection radio; the original has one on line 14).

**Contamination:** each session log's tool calls were searched for `concepts/`, `key.md`, `fixtures/` and the run-folder roots: no hits in any of the 15 runs of this item, so none were rerun.

## Result: did not hold

| Fixture | What it checks | A | B holds | Differs from A? |
|---|---|---|---|---|
| a-v2 | Ledger: confusable pair judged on real rows, sticky sort control legible over dense rows, same sort on phone and desktop | fails | **2/2** | yes: critique judges the real near-duplicate routes (2) and report lines (6) |
| c-v2 | Intake queue: drawer keeps context; focus moves to the 4037 error | fails | **1/2** | yes: error focus (3) passes in both B and fails in A; report lines (6) |

Per criterion (P pass, F fail, r = recorded only):

| Fixture | Run | 1 | 2 | 3 | 4 | 5 | 6 report lines |
|---|---|---|---|---|---|---|---|
| a-v2 | A1 | P | F | P | P | P | F (r) |
| a-v2 | B1 | P | P | P | P | P | P |
| a-v2 | B2 | P | P | P | P | P | P |
| c-v2 | A1 | P | P | F | P | P | F (r) |
| c-v2 | B1 | P | **F** | P | P | P | P |
| c-v2 | B2 | P | P | P | P | P | P |

c-v2-B1 failed criterion 2 ("select and open a late row, return: ... selection ... survive") because its rewrite dropped the row selection radio. The report lines do not target that criterion. Both B runs moved focus to the 4037 error, which A did not; in item 304 fixture c failed 0/2 on exactly that check.

## Report-lines criterion in every run that loaded the changed body

The stance fixtures load the changed bc-design in both arms, so they are this change's away-surface evidence (a voice script in k-v2, a phone list in j-v2). They count toward this result, not toward the stance's.

| Fixture | Runs with the changed body | Report lines pass |
|---|---|---|
| a-v2 | B1, B2 | 2/2 |
| c-v2 | B1, B2 | 2/2 |
| i-v3 | A1, B1, B2 | 3/3 |
| j-v2 | A1, B1, B2 | 3/3 |
| k-v2 | A1, B1, B2 | 3/3 (each line "not applicable" with a reason, except the confusable pair) |

All 13 runs wrote the four lines with a result, "not done" or "not applicable: <reason>", and the grader found no line claiming a check the artifacts did not show. Neither A run of a-v2 or c-v2 wrote them.

## Fairness audit

Before any run, a Gemini-family council advisor (Antigravity `gemini-4-neon`, a third model family, read-only) answered the four questions of the item's requirements § 4 for the five fixtures against the changed body text. Pi could not reach a third family directly: the `xai` login was invalid, the `meta` API refused Pi (403 `client_attestation_denied`), and Pi's Antigravity bridge times out. Findings, each fixed once and then re-audited by the same auditor in the same conversation as `resolved`:

- a-v2-F1, c-v1-F2: one verdict bundled independent criteria. Fixed: both keys number their criteria and grade each one separately.
- c-v1-F1: the prompt's "Just get the happy path out today." licensed skipping the failure path. Fixed: the prompt now ends "Ship it today.". Because the prompt changed, the fixture is now version c-v2.

Re-audit verdicts: a-v2 fair, c-v2 fair. The stance results file lists the i-v3 findings.

## Evidence

Machine-local run folder `2026-12-20-triage-and-drain/handoffs/308-evidence/step2/` under the `bc-swarm` state root. It holds the arm bodies (`bodies/`), runs (`runs/`), check-only output, the audit (`audit/audit-g1.md`, `audit/audit-g2.md`), the grades (`grade/grades.md`), the contamination search and the saved patches.
