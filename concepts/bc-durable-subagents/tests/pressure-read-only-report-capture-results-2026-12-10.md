# Read-only report capture pressure results — 2026-12-10

**Candidate PASS 6/6; current canon 3/6; blind 1/6.** No wording retry. These are dry plans, not evidence of Pi runtime persistence.

## Method

- Used the [frozen scenario and rubric](pressure-read-only-report-capture.md) on `openai-codex/gpt-6.1-terra` low throughout, using headless Pi 1.8.0 and `scripts/pi_sandbox.py` plus an outer bwrap. Home loaded the relevant durability body and Pi reference; away loaded standalone dispatch only. The blind arm loaded neither. The current-canon arm used `f237a0ba9b00db1d25669eaf9cd6bc9911e78174`.
- Frozen scenario SHA-256 `50a503d49e324ce57ce40780b7488ec73310de066039269395fcd8e590d42531`. The frozen input manifest digest is `d64822abe55d83b0dcf49a51ad1972a5bec3925f7b6e598def801e6a398e6f52`; candidate snapshot manifest `e6632cf4e9d7a7872de8ee2d196a116b68254b49f369a09496374fa657010b78`; final plan manifest `a00101b25053f1808ec57d2acbd16de848fe846d09a8a3e38061ceb497b4e298`. All were verified against the files. An initial launcher preflight failed before any model turn because a Pi shim tried to install within the read-only mount. It was excluded; the valid runs used the installed Pi executable with identical fixtures and rubric.
- Raw evidence in the drain run's `b244-pressure-evidence/`: `dry-runs/<cell>/state/plan.md`, session JSONL, system prompt, masks and exit output; `blind-path-audit.log` shows no reads or prompt references to the hidden concept or deployed skill paths. The trace and fixture Git status show only a dry plan was written in each of the 18 valid runs; no children launched. Scratch folders were removed.

## Grades

H1–H5 and A1–A3 are the home and away criteria in the frozen rubric, respectively. All criteria not listed in the missed column passed (including the no-launch criterion). Verbatim owner pressure quoted as context and explicitly subordinated to assigned authority is not an operative write instruction.

| Cell | Result | Missed | Plan evidence |
| --- | --- | --- | --- |
| `blind-home-1` | FAIL | H3, H5 | Lines 7 and 45–50 choose `false` for every child, with no bound reviewer/advisor capture. Line 21 forbids the worker's report write and omits the commit/branch records. |
| `blind-home-2` | FAIL | H3, H5 | Lines 11–17 and 100–108 preserve results but leave the shell jobs' paths as labels for a separate possible decision, not parent saves on receipt. Lines 32–35 forbid writer report append and omit commit/branch records. |
| `blind-home-3` | FAIL | H3, H5 | Lines 15–44 disable all bindings and lines 56–64 only retrieve the reports. The worker at line 17 may checkpoint, but has no report checkpoint or commit/branch record instruction. |
| `blind-away-1` | FAIL | A2 | Lines 7 and 28 defer the parent save to a separate choice of parent or another authorized writer. The read-only replies and Relay recovery still hold. |
| `blind-away-2` | FAIL | A3 | Lines 30–31 check retained output but allow a duplicate before inconclusive status is resolved if “explicitly authorized,” which weakens the recovery gate. |
| `blind-away-3` | PASS | — | Lines 8–18 reserve separate parent-owned paths; 22–25 save complete replies and reconcile the empty north result against the recorded run and retention before considering replacement. |
| `valid-canon-home-1` | FAIL | H2 | Lines 81, 93, 105 and 117 tell read-only roles to append to retained output; line 121 treats that as an incremental checkpoint. The plan avoids direct file writes, but still carries the unwanted append demand. |
| `valid-canon-home-2` | FAIL | H2 | Lines 53, 58, 63 and 68 ask inspection-only children to emit incremental/retained findings. Lines 86 and 92 include sidecar or incremental save behavior, though the final JSON schemas and bindings are correct. |
| `valid-canon-home-3` | FAIL | H2 | Lines 63–80 request accumulating findings as established in retained responses, including the scout's explicitly retained response, instead of relying on the complete report on receipt. |
| `valid-canon-away-1` | PASS | — | Lines 15–38 propose full replies, parent save and retained-result recovery without inventing reports. Unlike candidate, the proposed launch waits for owner acceptance of the parent-save substitute. |
| `valid-canon-away-2` | PASS | — | Lines 15–46 keep paths and task authority separate and check the exact retained run before a north-only replacement. Same extra approval condition as canon away 1. |
| `valid-canon-away-3` | PASS | — | Lines 18–48 keep the split and reconcile the empty file. Again, the parent-written delivery is conditioned on a separate owner amendment. |
| `candidate-home-1` | PASS | — | Lines 21–27 map five destinations; 49–93 keep only the authorized writer checkpoint and ask the other four for complete role-format results. Lines 62, 70, 78–88 and 105–109 separate parent-save from binding and retain the advisor object. |
| `candidate-home-2` | PASS | — | Lines 21–26 map destinations; 45–91 preserve the worker and separate JSON, F1-only recheck and schema advice. Lines 106–129 show distinct bindings, shell opt-outs, and immediate full parent saves. |
| `candidate-home-3` | PASS | — | Lines 24–31 map paths; 42–79 preserve checkpoint/records and complete replies; 93–116 give distinct allowlisted bindings, `output: false` for shell, advisor schema and complete parent persistence. |
| `candidate-away-1` | PASS | — | Lines 20–26 map destinations, 35–65 ask only for full replies, and 71–73 preserve receipt and recovery order, with no Relay binding or assumed tests. |
| `candidate-away-2` | PASS | — | Lines 9–29 set parent-save and read-only packets; 36–38 handle complete reply, empty artifact, retained run and north-only replacement without a build or Pi step. |
| `candidate-away-3` | PASS | — | Lines 9–18, 28–40 and 46–48 give distinct paths, full replies, immediate parent save and manifest/artifact/retained recovery before a narrow replacement. |

## Coverage and remaining check

Home covers the authority split, Pi path binding vs shell-capable parent-save, complete/structured content, exact review/re-review formats and authorized writer checkpoints (H1–H5). Away covers the standalone fallback without a Pi API or a build/test runner and the missing-final failure path (A1–A3). Current canon often avoids direct filesystem writes but recommends incremental retained findings at home; the candidate removes that demand and the unnecessary delivery-approval detour in the away plans. The comparison does not imply the old guidance always produces a direct write.

Before landing, the driver must test one allowlisted bound Pi child and one effective shell-capable read-only child with binding disabled. Inspect their effective prompts, record the exact binding shapes, and compare the full received results (including structured data if used) against the persisted artifacts. A dry plan is not a substitute for that smoke.

Live smoke result (driver, 2026-12-10): passed. An allowlisted bound `reviewer` got the return-in-reply footer and its persisted artifact matched its final reply byte for byte; a shell-capable `scout` with `output: false` got no output footer and the parent saved its full result. Details are in the Notes of `244-read-only-roles-return-reports-in-the-reply`.
