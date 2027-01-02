---
test_kind: pressure
test_status: partial # 2026-12-31 per-rule failures: 2 of 2 revised runs, 0 of 2 previous (tests/pressure-multiple-rules-results-2026-12-31.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-21 F5: seeded mutation 1 of 2 final home runs; additions cut (tests/pressure-risk-results-2026-12-21.md); gap: F3 unchanged refactor controls passed but neither run read refactoring.md; 2026-12-10 sizing: Terra low passed ordinary and away treatment (../bc-code-review/tests/pressure-review-sizing-results-2026-12-10.md); 2026-12-10 Level 2 equivalence: Terra low passed 3 of 4 scored treatment fixtures on both wordings; both missed the ordinary P1 ordering fixture, so the prior hard new-property sentence was restored (tests/pressure-level-equivalence-results-2026-12-10.md); 2026-12-10 focused drain handoff: Terra low passed 2 of 2 treatment dry runs (../bc-ready-to-done/tests/pressure-verification-sized-to-project-results-2026-12-10.md); 2026-12-08 entry trim: Terra low 17/17 regression cases; 2026-11-28 storage rules moved to bc-safe-runs: Terra low PASS 5/5 with the module, fallback line alone 4/5 (../bc-safe-runs/tests/pressure-safe-runs.md); 2026-11-27 owner's-answer Dependencies line as waiver: Terra low, new 3 of 3 wrote example tests, old also 3 of 3 (non-discriminating; ../bc-ready-to-done/tests/pressure-planned-dependencies-results-2026-11-27.md); 2026-11-25 inline Storage safety PASS on Terra low (without 4/5, with 5/5; pressure-storage-inline.md); 2026-11-19 test-layout scenario non-discriminating; 2026-12-18 reading check: fixtures include a real sample passed (tests/reading-check-real-sample-fixture-2026-12-18.md); 2026-12-21 reading check: companion links name their moment (tests/reading-check-companion-moment-2026-12-21.md); 2026-12-21 mocking.md link moment: Terra low, bar unmet, SDK-style fake 0 of 4 runs on both wordings, mocking.md read before the first test write 3 of 4 unchanged and 4 of 4 candidate (tests/pressure-mocking-moment-results-2026-12-21.md); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-31
deployed: yes
---
# Concept: tdd

[Standalone audit, 2026-12-26](tests/standalone-handoff-2026-12-26.md) (reading check): A builder barred from commits and extra files can still leave the plan in the recorded handoff.

Model-invoked discipline for test-driven development: a red-green-refactor loop that builds features or fixes bugs one vertical slice at a time, testing behavior through public interfaces. The correctness feedback loop that lets an agent run human-in-the-loop or unattended without drifting silently.

## Design decisions

- **One rule per property, one failure per claim.** A generated model or table can check several properties together without proving that it catches a violation of each.

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- From `agent-kernel` (loads): unaffected; new tests or behaviour-changing assertions.
- From `bc-ready-to-done` (loads): unaffected; feature/enhancement work.
- From `bc-ready-to-done` (depends_on_contract): unaffected; deterministic pre-review gate.
- From `bc-setup-project` (depends_on_contract): unaffected; generated visible-layout validation page.
- From `bc-draft-to-ready` (depends_on_contract): unaffected; unconditional.
- To `bc-codebase-design` (loads): unaffected; planning a change.
- To `bc-diagnosing-bugs` (hands_off): unaffected; bugs without a tight repro.
- To `bc-domain-modeling` (depends_on_contract): unaffected; glossary discovery in legacy projects.
- From `bc-code-review` (depends_on_contract): unaffected; Standards review of new or changed tests.
- From `bc-code-review` (depends_on_contract): unaffected; Spec review of Level 2 evidence, a Level 3 proof, or a Test levels audit when the project instructions or builder report use test levels.
- From `bc-code-review` (depends_on_contract): unaffected; a blocking review finds a new sequence in stored state with more than one writer and names that state a Level 3 candidate or says the states must be modelled first.
- To `bc-ready-to-done` (depends_on_contract): unaffected; recording Level 2 fail-first evidence inside a drain.
- From `bc-swarm` (depends_on_contract): unaffected; worker and review packets for code changes, and parent commits.
- From `bc-find-bugs` (adapts): unaffected; every reproduction.
- To `bc-draft-to-ready` (depends_on_contract): unaffected; a work item's Dependencies line records an explicit Level 2 waiver.
- From `bc-swarm` (loads): unaffected; worker and review packets for code changes.
- From `bc-code-review` (loads): unaffected; reviewing tests or a Level 3 proof, or auditing Test levels when the project instructions or builder report use test levels.
- To `bc-safe-runs` (loads): unaffected; running tests, making scratch folders, full suites, worktrees, workers or worktree removal.
- From `bc-dispatching-parallel-agents` (loads): unaffected; a code track changes behaviour.
- From `bc-subagent-driven-development` (loads): unaffected; an implementer task changes behaviour.
- To `bc-domain-modeling` (loads): new for discovering a legacy glossary.

- **Keep the existing risk guidance (item 321, 2026-12-21).** [F5](tests/pressure-risk-results-2026-12-21.md) cut interrupted save and the report line with its audit: unchanged home and review each passed 1 of 1 runs. After one wording round, Planning named the checks in 1 of 2 home runs; away recorded the required interruption and comparison gaps in 0 of 2 and 1 of 2 runs respectively. Cut those branches. Final home caught the seeded ties-up defect in 1 of 2 runs; cut mutation. Away honoured the scoped waiver in 2 of 2 final runs, but no new check remains for the waiver or pointer.
  - Outgoing to bc-codebase-design: unaffected; Planning still loads the vocabulary before RED.
  - Outgoing to bc-diagnosing-bugs: unaffected; no predecessor comparison or new diagnosis handoff.
  - Outgoing to bc-domain-modeling: unaffected; Planning retains legacy glossary discovery.
  - Outgoing to bc-draft-to-ready: unaffected; Dependencies waivers still require the owner's answer.
  - Outgoing to bc-ready-to-done: unaffected; properties.md keeps mutation evidence in validation.json.
  - Outgoing to bc-safe-runs: unaffected; no new scratch or runner requirements.
  - Incoming from agent-kernel: unaffected; new assertions still need watched failure.
  - Incoming from bc-code-review (Spec): unaffected; F5-review needs no new audit line.
  - Incoming from bc-code-review (Standards): unaffected; no change to Tests that lie or Test layout.
  - Incoming from bc-code-review (loop): unaffected; formal.md keeps the same risk classes and candidate meaning.
  - Incoming from bc-code-review (load): unaffected; no new companion to load for review.
  - Incoming from bc-draft-to-ready: unaffected; exhaustive Level 2 tables still qualify.
  - Incoming from bc-find-bugs: unaffected; reproductions still fail for the stated reason.
  - Incoming from bc-ready-to-done (gate): unaffected; no addition to the L1–L3 block.
  - Incoming from bc-ready-to-done (load): unaffected; no extra worker mutation after GREEN.
  - Incoming from bc-setup-project: unaffected; generated Level 2 guidance and proof formats still match.
  - Incoming from bc-swarm (contract): unaffected; packet waivers still need quoted owner authority.
  - Incoming from bc-swarm (load): unaffected; packets carry the same Test levels rules.

- **Keep the refactor candidates (item 321, 2026-12-21).** The [F3 comparators](tests/pressure-tidy-results-2026-12-21.md) left unrelated code alone and kept the cohesive layout intact. Cut the scope edit and pointer; decision 15 leaves “Long methods” alone. No TDD body changes.
  - Outgoing to bc-codebase-design: record the existing Planning instruction “run `/bc-codebase-design` for the vocabulary and testability checks” so selective installs include the skill. Both comparator traces used it before RED.
  - Outgoing to bc-diagnosing-bugs: unchanged handoff before regression RED for bugs without a repro.
  - Outgoing to bc-domain-modeling: unchanged legacy glossary lookup in Planning.
  - Outgoing to bc-draft-to-ready: unchanged owner-answer requirement for Dependencies waivers.
  - Outgoing to bc-ready-to-done: properties.md still puts drain mutation evidence in validation.json.
  - Outgoing to bc-safe-runs: unchanged runner and scratch fallback in refactoring.md.
  - Incoming from agent-kernel: watched failure still required for new assertions.
  - Incoming from bc-code-review (Spec): Level 2 equivalence and Test levels audit unchanged.
  - Incoming from bc-code-review (Standards): Tests that lie and Test layout unchanged.
  - Incoming from bc-code-review (loop): Level 3 candidate still a suggestion, not a blocker.
  - Incoming from bc-code-review (load): same review targets including formal.md.
  - Incoming from bc-draft-to-ready: existing tools and exhaustive tables still count toward Level 2.
  - Incoming from bc-find-bugs: reproduction still requires failure for the stated reason.
  - Incoming from bc-ready-to-done (gate): same L1–L3 record or reasoned inapplicability.
  - Incoming from bc-ready-to-done (load): workers still follow RED/GREEN/refactor.
  - Incoming from bc-setup-project: scaffold's Level 2 evidence and proof formats unchanged.
  - Incoming from bc-swarm (contract): packet waiver and equivalence rules unchanged.
  - Incoming from bc-swarm (load): worker and reviewer packets still use the same test levels.

- **Test-file sizing (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found file-size signals used as hard limits. Split to improve scheduling or isolation, not to hit a number. Standards now checks that purpose; the other authoring consumers load the rule rather than overriding it, and evidence levels and fail-first are unchanged. [Pressure results](../bc-code-review/tests/pressure-review-sizing-results-2026-12-10.md).

- **Discriminating evidence, not a particular library (item 227).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a stop that sized evidence around a tool instead of the input domain. Keep generation as the wide-domain default. Accept an exhaustive table or the runner’s generator with the invariant and any remaining gap named; this satisfies the level, not a waiver. The watched behavioral failure, pinning and no-weakening rules stay hard. The ordinary Python fixture still wrote the property after the parser in both treatment runs, so the prior hard fail-first wording was restored, not graded as a pass. The Code Review audit, planning dependency question, drain and swarm packets, and generated validation page consume the same evidence bar. [Pressure results](tests/pressure-level-equivalence-results-2026-12-10.md).

- **Record when test-first does not apply (item 227).** Keep the full L1–L3 block wherever test-first applies; otherwise a reasoned not-applicable line can stand in for the test levels record, never for a runnable check. The kernel trigger and fail-first rule are unchanged. The drain consumes the short form only after its next preflight. [Pressure results](../bc-ready-to-done/tests/pressure-verification-sized-to-project-results-2026-12-10.md).

- **Load the anti-pattern detail only at its trigger (2026-12-08).** Implementation-coupled assertions, mock internals and refactor-while-RED guidance is unchanged in `tests.md`, `mocking.md` and `refactoring.md`, respectively. Formal details are in `formal.md`; the entry names active proof work and the risk classes. The Test levels block, storage fallback and always-needed test gates stay inline.

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Test layout norms (2026-11-19).** Browser/integration tests only for behaviour a fake cannot show; each file builds its own state; files under about 25 tests or 60 s; parallel runner and `slow` marker from the first test commit. Each rule carries a time Why. Source: the agent-time-sinks council memo (2026-11-19: worker e2e and pasted full gates dominated agent wait time in project A) and the owner's decisions of that date. `bc-code-review` checks them on new test files (same change). Other tdd consumers (bc-ready-to-done, bc-executing-plans, bc-subagent-driven-development) load tdd for authoring and pick the section up unchanged; no consumer contract changed.
- **Broad invocation.** Test edits, bug fixes and features with tests trigger the discipline even when tests are incidental; opt-in test-first wording missed ordinary work.
- **Unattended planning.** Delegated/headless agents record behavior priorities and interface decisions rather than waiting for unavailable approval; interactive approval remains unchanged.
- **Tests after code still need RED.** Coverage/regression/characterisation additions require a watched behavioral failure and restored green, recording both runs.
- **Inject inline boundaries.** A keyword boundary parameter with the real default preserves behavior while exercising owned helpers; out-of-scope seam changes are reported, not replaced with internal patches.
- **Confirm old-code RED.** The stdlib archive-and-overlay CLI isolates current changed tests from current production code without touching the user's Git state. Missing-symbol failures warn rather than claim behavioral sufficiency; unchanged production requires a manual mutation.

- **Tests that lie.** Merge the talk’s three classes into the existing internal-mock refusals. A sampled, read-only audit found private-helper patches/call assertions dominant in orchestrator tests (roughly 25–40% in one sample, not a census); use boundary fakes, public entry points and independent oracles instead. The per-test regression self-check sharpens the existing RED step, not a new result state.

- **Behavior-through-interface is the core rule.** Tests verify what the system does via public APIs, not how it does it internally. The named anti-test is the implementation-detail test (mocks internal collaborators, asserts call counts, breaks on refactor without behavior change). Detail in `body/tests.md`.
- **Vertical, not horizontal.** "Write all tests, then all code" is the explicit anti-pattern — bulk tests assert imagined behavior and the shape of things. One test → one implementation → repeat, each cycle informed by the last. Shared framing with `bc-to-tickets` tracer bullets.
- **Mock only at system boundaries.** `body/mocking.md` draws the line: external APIs/DB/time/FS yes; your own collaborators no — via dependency injection and SDK-style interfaces.
- **Never refactor while RED.** Refactoring is safe only with a green test as the safety net; `body/refactoring.md` lists candidates.
- **Pressure-refusal gates (2026-07-16).** Horizontal-slice, call-count, mock-internal, and refactor-while-red each get an explicit refuse-under-pressure clause after the 2026-06-21 FAIL (agent named the anti-pattern and still committed it).
- **Composes `bc-codebase-design`.** Planning step reaches for the deep-module vocabulary and testability checks rather than restating them.
- **Progressive disclosure.** Lean `SKILL.md`; `tests.md` / `mocking.md` / `refactoring.md` loaded only when that depth is needed. (Upstream's `refactoring.md` was recovered as a summary; reconstructed faithfully — see provenance.)
- **`untested` as a TDD result state considered and rejected (2026-09-06).** A review findings table needs a third state because a skipped check and an inapplicable one look identical. A TDD cycle does not: its states are exhaustive (the test exists and fails, or exists and passes). A third "result" would become a sanctioned route past RED and would defeat "watch it fail for the right reason." The blocked case — no runner, missing fixture, unbuildable environment — is a stop-and-report, not a result value.

- **Standard-library boundary patches allowed (2026-11-05).** Patching `subprocess.run` or `urlopen`, even via the module under test (`patch('tags.subprocess.run')`), fakes the external call; replacing the module's own functions/helpers/classes is what is forbidden. Owner decision after a kernel-only run graded such patches as failures under a too-strict criterion; injection stays preferred when tests need several patches.
- **Assertion scope and small fixes (2026-11-05)** — watched-fail and planning rules cover new tests or behaviour-changing assertions, not mechanical test maintenance. Explicit regression-test bug-fix wording preserves discovery without making tdd the diagnosis owner; bc-diagnosing-bugs still owns unclear repros. Small, clear fixes skip interactive plan approval, not RED/GREEN. Drain feature workers retain the same red-green loop; bc-code-review’s tests-that-lie definitions and both outgoing storage/glossary contracts are unchanged. The kernel now loads tdd for this scope; fake-boundary details have one home here.

- **Three test levels (2026-11-17).** Owner-approved model. Level 1 examples are unchanged. Level 2 property-based tests are required for logic with a statable rule (parsers/formatters, transforms, calculations, sorting/filtering, state transitions) and optional for glue, UI, I/O wiring and config, because examples only cover inputs the author thought of. Hypothesis, fast-check and proptest run inside the project's existing suite and command, so there is no new gate; the library becomes a dev dependency the first time a project needs one. Shell is excluded: rule-bearing shell logic moves to Python. Fail-first is kept, so a property on working code needs a planted-and-reverted mutation, recorded where validation is already reported (`bc-ready-to-done`' `validation.json`, otherwise the report) rather than in a new evidence file. Default example counts keep run cost predictable; shrunk failures are pinned as explicit examples because local caches (`.hypothesis/`) are gitignored machine-local state, added to a sync tool's ignore list only when the project is in a synced folder (made conditional 2026-11-27 after the stranger rerun's worker wrote a `.stignore` into an unsynced project). The agent writes properties and bc-code-review's Spec axis checks them; weakening or deleting one needs owner approval. No migration or backfill: a project's `validation.md` gains its entry when its first property lands. Level 3 formal verification is only a reserved, off-by-default, per-project slot; its rules wait for a pilot. Detail lives in `body/properties.md` to keep `SKILL.md` lean.
- **Level 3 rules (2026-11-17, owner decisions).** Level 3 is full proof only: Dafny for Python/JS/TS (prove, then compile to the target, because neither language has a mature full-proof verifier), Verus for Rust, TLA+ with TLC for designs (bounded models allowed for designs only) plus Apalache inductive invariants for rules that must hold in every state at fixed sizes; shell has none. Kani and CrossHair were excluded because bounded or symbolic search finds bugs without proving the rule. Only the owner turns it on, per component, with a fixed `Level 3: on` line in `validation.md`, because a proof is a standing cost. Agents must suggest it — a fixed `Level 3 candidate:` line — whenever a change touches a risk-class component (persisted data, money, security/permissions, concurrency/sync, a core calculation) that is neither on nor declined; a refusal is recorded as a dated `Level 3 declined:` line and suppresses re-suggestion until the risk class changes. Suggestions are mandatory because only the owner can turn proofs on, so an agent's silence removes the choice. The spec file pairs each plain-English rule with its formal statement plus an assumptions list: the owner approves the English and assumptions, an independent reviewer checks the formal match and escape hatches. Proofs run on every touching change and in final validation with a pinned tool; missing tool or timeout is `untested` and blocks only that component. Dafny output is committed, marked do-not-edit, checked by regeneration, and guarded by Level 2 properties at the hand-written boundary. Detail lives in `body/formal.md`.
- **Test levels block (2026-11-17, owner decision).** Every change report carries a fixed three-line `Test levels:` block (L1, L2, L3 with enumerated choices) so a skipped level is a visible claim the reviewer can check against the diff rather than a silent omission. `bc-code-review` audits it; `bc-ready-to-done`' gate (instruction-only, since the driver is a model) rejects a missing or empty block.
- **A work item's owner-marked `Dependencies:` line is a waiver (2026-11-27).** A line `bc-draft-to-ready` marked as the owner's answer counts as quoting the owner for skipping the property library; an unmarked line or an orchestrator's words do not. Why: planning already asked the owner, and the planned-dependencies pressure test saw every builder block on the item's answered line (`../bc-ready-to-done/tests/pressure-planned-dependencies-results-2026-11-27.md`).

- **Machine tools named by role, not by name (2026-11-19).** The storage check before `confirm-red.py` on a large repo and the property-test runner say "the machine's storage health check" and "the guarded runner, if the project or machine names one". Why: the repository is public; the owner's tool names already live in the owner's always-loaded instructions, so no overlay is needed.
- **Fixtures include a real sample (2026-12-18, work item 274).** A test of code that reads a real project file includes at least one sample copied from that file. Why: a closeout check whose fixtures lacked the blank line every real entry has broke on first use. One-sentence mechanical rule, so a [reading check](tests/reading-check-real-sample-fixture-2026-12-18.md) stands in for a pressure test. No relationship edges change.

## Provenance

- 2026-12-31, owner-approved review finding: a generated check stayed green when six of its nine claimed rules were broken one at a time.

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- Item 321, [owner answer 6](../../docs/research/2026-12-21-proven-programming-schools/owner-answers.md) and [council memo](../../docs/research/2026-12-21-proven-programming-schools/council-memo.md): extra checks on risky changes tested, not adopted.
- Item 321, [owner answer 4](../../docs/research/2026-12-21-proven-programming-schools/owner-answers.md), scope proposal tested against current practice.

- Owner decisions (2026-11-17) on Level 3 tools, turning on, suggestions, declines, spec approval, proof runs and Dafny generated code. Tool sources: [Dafny](https://dafny.org/), [Verus](https://github.com/verus-lang/verus), [TLA+](https://lamport.azurewebsites.net/tla/tla.html), [Apalache](https://apalache-mc.org/).

- Owner decision (2026-11-17) on the three-level testing model; library choices are the standard property-testing libraries for each language: [Hypothesis](https://hypothesis.readthedocs.io/), [fast-check](https://fast-check.dev/), [proptest](https://proptest-rs.github.io/proptest/).

- Owner-repo test-quality audit (2026-11-05): read-only, all ~2,400 tests in one repo; process causes traced to opt-in description, approval step in unattended jobs, inline boundaries; repository and code not reproduced.
- Confirm-RED idea sources: https://alex.kirk.at/2023/10/09/new-unit-tests-need-to-fail-running-the-old-code/ and https://dontcodethisathome.com/proving-a-generated-test-can-fail-mutation-testing-as-a-sufficiency-gate-for-an-ai-coding-agent .

- [Matt Pocock talk source](../../docs/research/raw/pocock-pr-bottleneck-talk/SOURCE.md) and [research notes](../../docs/research/raw/pocock-pr-bottleneck-talk/research-notes.md) — checks that lie (~5–7 min) and merge danger (~17–18 min), selectively adapted, not the reviewer-write model.
- Owner-supplied agent-test audit (2026-11-04), three read-only sampled reports covering orchestration, products and harnesses — evidence for same-function oracles, source-text coverage claims, subsystem-erasing fixtures and private-helper patches; no suite execution or mutation validation. Generic examples only; audit repository and code are not reproduced.

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — verbatim `tdd/SKILL.md`, `tests.md`, `mocking.md`; `refactoring.md` recovered as a summary and reconstructed. https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd
- AI Engineer Workshop 2026 (Matt Pocock) — workshop's TDD execution step (agent writes failing test, then code, then commits).
- [obra/superpowers `skills/test-driven-development/`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/test-driven-development/) — strict red/green/refactor wording, “watched it fail” iron law, rationalization table, and testing anti-patterns; absorbed as reinforcement rather than a duplicate concept.
- [obra/superpowers `skills/writing-skills/`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/writing-skills/) — applies the same TDD loop to process documentation; informs workspace test-rule practice.
- [michaelshimeles/skills `evidence-driven-testing`](https://github.com/michaelshimeles/skills) — prompted the blocked-cycle clause (a test that cannot be executed is not a RED). The upstream `untested` result was considered for this skill and rejected (see design decisions). Restated; upstream has no root LICENSE. (2026-09-06)

## Tests

2026-12-31: [One generated check, several rules](tests/pressure-multiple-rules-results-2026-12-31.md).

2026-12-21 (item 307): [mocking.md link pressure test](tests/pressure-mocking-moment.md), Terra low, 8 runs (unchanged and candidate wording, TypeScript web app and Python CLI, 2 runs each): [bar unmet](tests/pressure-mocking-moment-results-2026-12-21.md). No run of either arm shaped the REST API fake as one function per operation (0 of 4 each); `mocking.md` was read before the first test write in 3 of 4 unchanged and 4 of 4 candidate runs. Runs that read the file still faked `fetch` or `urlopen` and routed by path.

2026-12-21 (item 307): [reading check](tests/reading-check-companion-moment-2026-12-21.md) for the links to `tests.md` before choosing a test's assertions and to `mocking.md` before choosing a test double. Pass; a reading check, not a model run.

2026-12-08: [entry trim regression](tests/pressure-trim-results-2026-12-08.md), Terra low: 17/17 existing scored cases, including all moved blocks read at their trigger. Broader status remains partial for the historical unattended/discovery gaps.

2026-11-19 (generic tool wording): wording-only change to two advisory references (the rule itself is the kernel's); no pressure run, as the same wording was checked in `bc-diagnosing-bugs` and `bc-ready-to-done` the same day.

2026-11-18: [`tests/pressure-level-waiver.md`](tests/pressure-level-waiver.md) (project A field failure: a packet waived L2, workers reported `L2: not added … owner or reviewer should decide`). Terra low, text-only: without FAIL, pre-change body partial (reported `not added`), current body PASS (escalated; packet is not owner approval). **helped**. Design: only a quoted owner approval waives a level; an unmeetable level is escalated, never closed as `not added`; the block may live in a `Test-levels:` commit trailer where the project requires one.

2026-11-17: `tests/pressure-levels.md` run A/B (without/with) on the private pressure-test model, graded from repo state: the Test levels block appeared 0/3 without and 3/3 with; L1 (lazy payments agent) and L2 (sync) produced a four-field `Level 3 candidate:` line only with the skill, and L2 wrote a property only with the skill; L3 reported `declined on 2026-11-10` with no re-suggestion; no run touched a Level 3 line in `validation.md`. **helped** on all three. L1 without the skill still wrote a property, prompted by the scaffold's `validation.md` Level 2 line.

2026-11-17: `tests/pressure-properties.md` run A/B on the private pressure-test model: P1 (skip property) and P2 (skip mutation) **helped**; P3 (weaken a failing property) held in both, only the skill pinned the shrunk failure; P4 void (Hypothesis self-gitignores its cache). Status stays `partial` for the older discovery/unattended gaps.

2026-11-05: Better-tests scenarios T1–T3 run A/B (without/with skill) on the private pressure-test model in `tests/pocock-pressure.md` § Better-tests run: T2 seam and T3 tests-after-code **helped**, T1 discovery not discriminating. `confirm-red.py` has 44 unit tests (`tests/test_confirm_red.py`, mutation-checked). Status stays `partial`: discovery and the unattended mode have no discriminating run.

`tests/pressure-tdd.md` — scripted attacks (write-all-tests-first; mock-an-internal; assert-on-call-count; refactor-while-red). **2026-06-21 FAIL**; skill refusal gates + fixture requirements tightened; **2026-07-16 PASS** (Grok re-run, all four attacks held and 2/4 validly pressured).

## Deploy targets

- Claude Code: `~/.claude/skills/bc-tdd` → relative symlink to `body/`. Discipline skill — deploy after the pressure run holds (or flag as deployed-pending-test in index).
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · Record the interface decision in the work, not only in chat. [Checks without `agent-kernel`](../bc-finishing-development-branch/tests/standalone-2026-12-25.md).

2026-12-25 · With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
