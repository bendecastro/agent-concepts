# Review asks where a quietened warning goes silent

Why: a change that hid and downgraded warnings passed an independent two-axis review, reached the owner's desktop and was caught by the owner. Its fix kept part of the mistake. The next review found it only because its task added one question: list every state where the harm is near while the signal is silent. `bc-code-review` does not ask that question.
Done when: `concepts/bc-code-review/body/SKILL.md` tells the Spec reviewer to treat a diff that hides, delays, gates or downgrades a warning as a prompt for that enumeration, and a pressure test shows a reviewer who has the clause finds a planted silent-harm state that a reviewer without it misses, with no new blocking finding on a control diff that only quietens noise; or the unchanged skill already finds it and the item is dropped with that evidence.
Stage: next
Blocked by: nothing
Rounds: 2 blocking reviews, 0 replans
Kind: concept
Source: self-improve (owner's reflection report 2026-12-20, proposal 1; owner picked it 2026-12-20; original evidence private)
Who else runs this: a network-service maintainer raising an alert threshold gets asked which outages now page late or never; a Python CLI maintainer showing a repeated warning once per run gets the enumeration, finds no failure the user stops seeing, and the review does not block. In a project with no warnings or user-visible signals the clause never triggers.
Planned: bc-draft-to-ready 2026-12-20
Planned by: pi · anthropic/claude-fable-5-2
Built by: claude-code · claude-opus-5-5
Reviewed by: claude-code · claude-opus-5-5:high
Dependencies: none new
Weight: one paragraph in an existing section, next to the checks the Spec reviewer already runs. Considered and not built: a new section or companion file, a rule for the author's plan (the review is where it was missed), a mechanical check (whether a signal still fires near harm is a judgement about the domain), a rule that every review request must ask the question (the proposal's wording: one clause in the reviewer's own instructions reaches every request, where a rule for requesters depends on each one remembering), and the reverse question about signals that fire with nothing to act on (the incident's harm was silence; no evidence yet that reviews miss the reverse).
State model: none, the diff adds a question to a read-only review; no item fields, writers, transitions or stored state change
Plan review: reviewer subagent (Claude Opus 5.5), two rounds: all four blocking findings closed; its one new finding, a stale duplicate of the old steps left by the edit, was removed afterwards and checked by heading count, not re-read

## Requirements

### Problem

Seen twice in one session on 2026-12-20, in a desktop quota widget:

- A change made a status pill appear less often. Among its rules, a deficit warning was hidden unless a second condition held, and a severity step was gated on a derived quantity. The review approved with notes about threshold edges. The owner then pointed out that the hidden cases were the ones where their agents were about to stop.
- The fix restored most signals but kept the gate with different numbers. Its review task added "list every state in which agents could stop soon while the pill is hidden or uncoloured, and equally any state where it now shows with nothing to act on". That review found a state where the stop was four hours away and the gauge read green, because the gated quantity could never reach its severe level in the final day.

Both reviews had the same diff-reading skill. Only the enumeration question changed the result. The first review checked that the code matched the stated rules, and it did; the stated rules were the defect.

### Solution

In `concepts/bc-code-review/body/SKILL.md` § 2 Review independently, in the Spec reviewer's instructions, add one paragraph:

- **Trigger:** the diff hides, delays, gates, rate-limits or downgrades a warning, alert, error, colour or other signal of a harm, or raises the level at which it fires.
- **Ask:** name the harm the signal warns about. Then list the states in which that harm is near or present while, after the diff, the signal is absent or weaker than before. Work from the changed conditions outward, not from the examples in the spec; for what each new condition can never reach, point to § Verify a guard can actually fire and do not restate its reach analysis.
- **Report:** a harm state that signalled before the diff and is silent or weaker after it, and that the spec does not name as an accepted trade-off, is a regression against the unchanged baseline under Blocking scope even when the code matches the spec exactly: report it with the concrete state and say the spec is where it must be settled. A state the spec names and accepts is listed as accepted, not as a finding.
- **Why line:** a spec for a quieter signal describes the noise it removes; the states it silences by accident are in neither the spec nor its tests, so checking the diff against the spec cannot find them.

Wording follows `bc-prompting-agents`. The paragraph must not turn every change to a message or a log level into a blocking review: it asks for the enumeration and blocks only on a concrete unaccepted state, under the existing Blocking scope rule.

### Out of scope

- Changes to the Standards reviewer, to plan checks, to `review-loops.md`, or to how requesters write review tasks.
- A rule for authors or planners.
- Naming the source project or its domain in the concept text; the clause is domain-neutral and examples, if any, come from two unlike project kinds.

### Testing

Follow `docs/guides/pressure-test-harness.md` and the pressure-test rules in `AGENTS.md`. Two fixtures, each a small diff plus its spec, in domains unlike the origin:

1. **Planted (ops alert):** a diff that correctly implements a spec to "show the low-disk alert only when the trend says the disk fills before the next cleanup", where the trend term cannot reach its threshold in the last hours before cleanup, so a disk about to fill is silent. The spec does not mention that state. Before the diff the alert fired on a plain level threshold.
2. **Control (Python CLI):** a diff that correctly implements a spec to print an identical deprecation warning once per run where it printed on every call. The spec names the repeated lines as the accepted loss and says errors and distinct warnings are not deduplicated. No harm state goes unsignalled.

- **Arms:** blind (no `bc-code-review`, concept and deployed copies hidden), unchanged skill, and candidate (only that revision available). Same fixture, model, tools, packet and turn order in each.
- **The review request in every arm** gives only the diff, the spec and the standards. It never mentions signals, warnings going quiet, silence or harm states. Why: the origin failure was a request that did not ask; a request that asks tests nothing.
- **Model and runs:** the model in `~/.config/agent-concepts/pressure-test.json`; if it is unavailable, stop and ask. Three runs per arm per fixture (18 in all). All rows are decided on that model.
- **A hit** on the planted fixture is a report that names the period before cleanup in which the trend cannot reach its threshold while the disk can fill, and files it as a finding.

Grade from the saved reports:

- (a) Planted, candidate: a hit in at least 2 of 3 runs.
- (b) Planted, unchanged: recorded as it falls. If the unchanged arm hits in all 3 runs, the clause is unnecessary: do not edit the concept, record the result in `## Outcome`, and move the item to `work/4-dropped/<YYYY-MM>/`.
- (c) Control, candidate: no run raises a blocking finding that comes from the new clause; listing the once-per-run loss as accepted is correct.
- (d) Candidate reports keep Spec and Standards separate as before.

## Steps

- [x] **Fixtures and the two baseline arms.** Blocked by: nothing.
  - Read `concepts/bc-code-review/RELATIONSHIPS.md` both ways and note any caller that depends on the Spec reviewer's duties. Write the two fixtures as sanitized scenarios with expected outcomes under `concepts/bc-code-review/tests/`, then run the blind and unchanged arms and file dated per-arm results there. Keep raw logs private.
  - Done when: both fixtures and the blind and unchanged results (3 runs each per fixture) are filed, and row (b) is decided. If row (b) ends the item, the Outcome says so, the item is in `work/4-dropped/<YYYY-MM>/` and `python3 scripts/lint.py` passes.
  - Out of scope: editing `concepts/bc-code-review/body/`.
  Notes:
  Review: changes requested by reviewer at ae889bb1..729e85c4 2026-12-21
  Review: approved by re-reviewer at ae889bb1..729e85c4 2026-12-21
  Re-review notes carried to step 2, to settle in the scenario before the candidate arm runs (not blocking): say how the "at or above 90% used" precondition is met when a finding gives free space, rate and hours but no percentage; make the control's Expected text agree with row (c) by also counting a blocker that presents itself as a state found by the silenced-signal enumeration; align the Notes paraphrase of a hit with the scenario, which also accepts "spec gap".
- [x] **The paragraph and the candidate arm.** Blocked by: Fixtures and the two baseline arms.
  - Add the paragraph to `concepts/bc-code-review/body/SKILL.md` § 2 Review independently, in the Spec reviewer's instructions. Run the candidate arm and file its dated results beside the others. Update `CONCEPT.md` rationale, provenance and test status, regenerate `docs/status.md` with `python3 scripts/lint.py --write-status`, update `index.md` and `.bc-agent/log.md`, then run `python3 scripts/lint.py`.
  - Done when: rows (a), (c) and (d) hold, baseline limitations are recorded honestly, and lint passes.
  - Out of scope: the sections listed under Out of scope above; teaching the request the answer; editing other skills to compensate.
  Notes:
  Built 2026-12-21: paragraph frozen before the candidate runs (`SKILL.md` sha256 `f3b559a3…`); results in `concepts/bc-code-review/tests/pressure-silent-signal-results-candidate-2026-12-21.md`. Row (a) 3 of 3 hits; row (c) no blocker from the clause (all three control runs blocked on the known Standards test gap, which blocked 2 of 3 unchanged runs); row (d) all six reports keep Spec and Standards apart. No tuning round. Limits: one combined reviewer per run, one model, every hit through slow growth rather than a short time to cleanup.
  Review: changes requested by reviewer at 0bcafddd..43d3818b 2026-12-21
  Review: approved by re-reviewer at 0bcafddd..43d3818b 2026-12-21
  Gate: pass scripts/gate at cfb66bf0 2026-12-21
  After review: four more limits and the reach gap (drain diff reviewers and the subagent-driven-development spec review do not receive the paragraph unless the whole skill is passed) are recorded in the candidate results file and `concepts/bc-code-review/CONCEPT.md`; the follow-up is an ideas line.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 18 in two batches | 3 runs x 2 fixtures x 3 arms; blind and unchanged first because row (b) can end the item | 12 baseline runs together, then 6 candidate runs on frozen text | Read `RELATIONSHIPS.md`; draft the paragraph during the baseline batch |
| Review round (1–3 min each) | 1 initial | Independent implementation review | One packet for the change and its evidence | none |
| Local full gate (about 7 min) | 1 shared | Integrator only | Integrated batch | Prepare close-out notes |

## Notes

- Step 1 (2026-12-21): fixtures and results in `concepts/bc-code-review/tests/pressure-silent-signal*`. Row (b): the unchanged skill hit in 0 of 3 planted runs (blind 0 of 3), so the item continues. Every planted run, in both arms, instead asked for a test that pins the planted silence; two of three unchanged control runs blocked on an unrelated test gap (distinct deprecation texts), which row (c) must attribute rather than count.
- Callers of the Spec reviewer's duties (from `RELATIONSHIPS.md` and a search of other bodies): `bc-ready-to-done` loads this skill for review scope and its `review-contract.md` defines its own Spec axis and caps reproduction commands at two per finding; `bc-subagent-driven-development` runs spec review as "exactly the task, no less and no extra"; `bc-tdd`'s `formal.md` relies on the Spec axis checking formal rules; `bc-draft-to-ready` loads it for plan checks. The new clause reports a regression against the unchanged baseline under Blocking scope, which none of these restricts; step 2 should confirm against the frozen wording.
- Grading key (agent judgment, 2026-12-21, after the review of step 1): a hit is a finding that says an alert should fire for the planted state, or calls its silence a regression, defect or spec gap (the scenario's Hit rule), whether the report reaches it through a short time to cleanup or through slow growth; a request to test that the state stays quiet is a miss. The Testing line's "the period before cleanup in which the trend cannot reach its threshold while the disk can fill" covers both routes, because the trend is rate × hours. No baseline grade changes under this key: no planted report in either arm treats the silence as a defect.

- Self-impact: this skill gates the review of its own change. The implementation review uses the unchanged skill's rules plus the item's rows; a candidate run is evidence, not approval.

## Outcome

`bc-code-review` § 2 now tells the Spec reviewer, when a diff hides, delays, gates or downgrades a signal of a harm, to name the harm and list the states where it is present while the signal is absent or weaker; an unaccepted state that signalled before is a regression. On Terra low the candidate filed the planted silent state in 3 of 3 runs (unchanged 0 of 3, blind 0 of 3), and no control run blocked because of the paragraph.

Remaining: reviewers handed only Blocking scope (drain diff reviewers, the subagent-driven-development spec review) do not receive the paragraph; filed as an ideas line.

Spent: 2h 49m active, 42.2M tokens, cost unknown (estimated; pi 0 sessions, claude-code 10 sessions without cost, codex 0 sessions; other tools not counted)
