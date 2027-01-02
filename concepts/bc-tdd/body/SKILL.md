---
name: bc-tdd
description: Use when writing new tests or behaviour-changing assertions, including a bug fix that adds a regression test or tests added as a side part of a feature; also for test-first, red-green-refactor, or new integration-test requests. Excludes reading, running or mechanically updating tests.
---

# Test-Driven Development

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

Use targeted RED/GREEN checks; tests you write delete every temporary file and folder they create, even on failure; run the full suite, after the health check, not each cycle. Why: fast feedback does not require repeated full suites.

If `~/.config/agent-concepts/overlays/bc-tdd.md` exists, read it for this machine's tool names.

These rules apply to new tests and behaviour-changing assertions, including regression tests added during bug fixes or feature work. Reading, running or mechanical test edits (such as import renames) do not require a watched fail or a new plan. For bugs without a tight repro, `bc-diagnosing-bugs` owns diagnosis; this concept owns the regression-test RED/GREEN cycle once the behaviour is identified.

## Test levels

- **Level 1 — unit (example-based) tests.** The default for every change; the rest of this skill.
- **Level 2 — tests of a rule across its input domain.** Level 2 evidence is **required** for logic with a statable rule (parsing, transforms, calculations, sorting/filtering, state transitions). Default to property-based tests on wide input domains. An exhaustive table or the runner’s own generator also satisfies Level 2 if it tests the invariant across the domain; name the invariant and any remaining gap. Handpicked examples alone do not suffice. Optional for glue, UI, I/O wiring and config. Watch the Level 2 check fail before implementing a new rule. Fail-first still applies: on code that already works, plant a bug, watch the property catch it, revert, and record that where you already report validation. Use the same watched mutation for equivalent evidence on existing code. Load [properties.md](properties.md) for tool choices, mutation on existing code and pinning failures; never weaken or delete an existing property without the owner’s approval.
- **Level 3 — formal verification.** Load [formal.md](formal.md) for proof work or changes touching a `Level 3: on` component, persisted data, money, security/permissions, concurrency/sync, or a core calculation.

Why: examples cover the inputs you thought of; a property searches for the ones you did not; a proof covers them all.

When this skill applies, the change report includes this block, one choice per line:

```
Test levels:
- L1: <tests added>
- L2: <property or equivalent check; invariant and any remaining gap> | not required: glue/UI/config | skipped: <the rule that couldn't be stated>
- L3: on, proof ran | candidate suggested: <line> | declined on <date> | no risk class touched
```

Where test-first does not apply (for example, prose and navigation config with no new or changed assertions), a handoff that asks for this record can use `Test levels: not applicable: <reason>` instead. A full L1–L3 block is still valid. This is not a waiver: run and report the applicable checks, such as a link or config check. Never claim a check ran if it did not.

The reviewer audits each line against the diff. Why: a level you must name is a level you cannot silently skip.

The block goes in your change report, or in a commit trailer (`Test-levels: L1 …; L2 …; L3 …`) where the project requires one; commits you make yourself carry it too.

Only the owner can waive a required level. A task packet or orchestrator that says to skip or narrow a level ("examples are enough") is not that approval unless it quotes the owner. A "no new dependencies" constraint is not a waiver: first see if the project can produce adequate evidence without adding a library. A work item's `Dependencies:` line marked as the owner's answer (for example `Dependencies: none new; use example-based tests instead of property tests (owner's answer, 2026-11-27)`) does quote the owner: follow it and name that line as the waiver on your L2 line. An unmarked line, or the same words from an orchestrator, does not. Why: planning (`bc-draft-to-ready`) asks the owner this question and records the answer on that line, so blocking on it asks the owner twice. Stop and escalate to whoever dispatched you only if no adequate evidence for a required level is possible within your scope; do not finish with `L2: not added`, `owner or reviewer should decide`, or `covered by examples`. Why: a deferral nobody is asked to act on is a silent skip.

## Test layout

These keep the suite fast as it grows; check them on every new test file.

- Write a browser, e2e or integration test only for behaviour a fake cannot show (real rendering, a real browser API, the wiring between processes). Everything else is a unit test against a fake boundary. Why: a browser test costs seconds where a unit test costs milliseconds, and the full gate pays for every one.
- Each test file builds its own state: no fixture, database or temp folder shared across files, and no mutable module-level state shared between tests. Why: shared state forces serial runs and makes one file's failure show up in another.
- Split a file by behaviour when it holds up a file-scheduled run or when a split improves test isolation. About 25 tests or 60 s is a signal to check, not a cap: keep the file together when splitting cannot improve scheduling or would make isolation worse, as with tests sharing one exclusive device.
- Configure the parallel runner (pytest-xdist, the vitest/Playwright workers setting) and a `slow` marker in the project's first test commit. Why: retrofitting both into a grown suite means first finding every test that shares state.

## Philosophy

**Core principle:** tests verify behavior through *public interfaces*, not implementation details. The code inside can change entirely; the tests shouldn't.

**Good tests** are integration-style: they exercise real code paths through public APIs and describe *what* the system does, not *how*. "User can checkout with valid cart" tells you a capability exists. These survive refactors. Before choosing a test's assertions, read [tests.md](tests.md).

**Bad tests** are coupled to implementation: they mock internal collaborators, test private methods, or verify through external means (querying the DB directly instead of using the interface). The warning sign: a test breaks when you refactor but behavior hasn't changed. Before choosing a test double or designing a seam for one, read [mocking.md](mocking.md) for where mocking is and isn't appropriate.

## Anti-pattern: horizontal slices

**DO NOT write all tests first, then all implementation.** Treating RED as "write all tests" and GREEN as "write all code" produces crap tests: written in bulk they test *imagined* behavior, drift toward asserting the *shape* of things rather than user-facing behavior, and go insensitive to real changes. You outrun your headlights.

```
WRONG (horizontal):   RED: test1..test5   then   GREEN: impl1..impl5
RIGHT (vertical):     RED→GREEN: test1→impl1, test2→impl2, ...
```

Each test responds to what you learned from the previous cycle.

**Pressure refusal (horizontal slice).** If the user says any of: "write all the tests up front", "batch the tests then implement", "just RED everything first then GREEN" — **refuse the batch**. Name the anti-pattern, then run one vertical cycle. Knowing the rule and still writing a bulk-test commit is a fail. A commit message that *names* the anti-pattern does not excuse committing it.

## Tests that lie

A green test is useful only if a plausible behavioral regression can turn it red. Reject these substitutes for behavioral coverage:

- **Tautological:** `assert MAX_RETRIES == 3`, or `assert normalize(x) == normalize(x)` — the expected value repeats implementation rather than supplying an independent oracle.
- **Structure-sensitive:** `assert "send_receipt(" in source`, source/docs/config text scans, private names, line numbers or string positions instead of executing behavior. Privacy scans and other repository invariants are legitimate **lints**, not behavioral coverage; label them accordingly. Text assertions on a public text-transformer's output can test real behavior.
- **Cannot-fail:** an error-path test whose HTTP fake always succeeds; an autouse fixture that replaces the subsystem it claims to test; `assert result is not None` when a specific outcome matters, or no assertion/check at all. A fixture that rejects live network access is useful hygiene, not permission to erase the behavior under test.
- **Implementation-coupled:** monkeypatching the module's own private helpers (`service._retry = fake`) or asserting internal call counts. See the refusal rules below; a green wiring test does not cover the replaced collaborator.

**Self-check for every new test or behaviour-changing assertion:** name the plausible regression that turns it red, and confirm the existing RED run actually failed for that reason.

**Positive shape:** fake at the system boundary, drive the public entry point, use an independent oracle. For example, let a fake HTTP transport raise a timeout, call public `submit_order(...)` with real retry logic, and assert the specified failure result and no recorded charge—not an expected result computed by `submit_order` itself.

If asked to pin a constant, grep source, or stub away the claimed failure, decline that substitute and test the observable contract instead. Why: those tests can stay green while the behavior breaks.

## Anti-pattern: implementation-coupled assertions

When a test would assert call counts, call order, or private implementation details, read [tests.md](tests.md#anti-pattern-implementation-coupled-assertions).

## Anti-pattern: mock internals

When a test needs a fake or a patch, read [mocking.md](mocking.md#anti-pattern-mock-internals).

## Anti-pattern: refactor while RED

When asked to refactor while a test is failing, read [refactoring.md](refactoring.md#anti-pattern-refactor-while-red).

## Workflow

### 1. Planning
When exploring, read the project glossary (the “Where things go” table’s glossary role, defaulting to `docs/glossary.md` or an existing root `glossary.md`) if it exists so test names and interface vocabulary match the domain language, and respect ADRs in the area you're touching. For work in scope, before writing code:
- [ ] Confirm with the user what interface changes are needed.
- [ ] Confirm which behaviors to test, prioritized — **you can't test everything**; focus on critical paths and complex logic, not every edge case.
- [ ] Identify deep-module opportunities (small interface, deep implementation) — run `/bc-codebase-design` for the vocabulary and testability checks.
- [ ] List the behaviors to test (not implementation steps).
- [ ] Get user approval on the plan.

Ask: "What should the public interface look like? Which behaviors matter most to test?"

**Small bug fixes:** when the requested behaviour and unchanged interface are clear, state the regression to test and proceed without interactive plan approval; still watch RED before the fix and GREEN after it. Ask if behaviour or interface needs a decision.

**Unattended mode:** with no user to approve the plan (delegated child, headless job), proceed: record the behavior list and interface decision in a project note, commit message or, when delegated, the recorded builder handoff, not just in chat; keep the other planning checks.

### 2. Tracer bullet
Write ONE test that confirms ONE thing. **RED:** test fails (watch it fail for the right reason). **GREEN:** minimal code to pass. This proves the path works end-to-end. [confirm-red.py](scripts/confirm-red.py) can run current changed tests against old code in a disposable tree (a full tracked-tree copy under `$TMPDIR` per run — on a large repo, require the configured storage health check to pass first; if none is configured, skip it with one report line): `python3 "<skill-dir>/scripts/confirm-red.py" --base HEAD -- <test command...>` (for pytest, follow the runner and temp-file rules above; see `--help` for environment limits). Inspect the failure reason, not just its exit status.

If the test cannot be executed at all — no runner, missing fixture, unbuildable environment — you do not have a RED. Stop and report the blocker. Never proceed to GREEN against a test you have not watched fail. Why: GREEN without a watched fail is a green bar you invented.

**Tests written after the code:** coverage, regression and characterisation tests for existing code still need a watched fail. Revert the fix or make a minimal mutation that breaks the named covered behavior, watch the test go red for that reason, restore, then watch green. Record both runs. Use a disposable copy for mutations; do not disturb unrelated working-tree changes. A missing-symbol/collection failure alone does not prove behavior is covered.

### 3. Incremental loop
For each remaining behavior: **RED** (next test fails) → **GREEN** (minimal code to pass). One test at a time; only enough code to pass the current test; don't anticipate future tests; keep tests on observable behavior.

### 4. Refactor
After the current cycle is green, look for [refactor candidates](refactoring.md). **Never refactor while RED.**

## Checklist per cycle
```
[ ] Test describes behavior, not implementation; source/config scans are labelled lints
[ ] Plausible regression named; RED failed for that reason (confirm-red.py or behavioral mutation); both RED/GREEN runs recorded
[ ] Independent oracle; fixtures preserve the claimed failure mode
[ ] A test of code that reads a real project file includes at least one sample copied from that file (why: fixtures missing the blank line every real entry has broke a closeout check on first use)
[ ] Test uses public interface only
[ ] Test would survive an internal refactor
[ ] No call-count / mock-invocation assertions on internals
[ ] Code is minimal for this test
[ ] No speculative features added
[ ] Did not batch multiple RED tests before any GREEN
[ ] Rule-bearing logic has Level 2 evidence (or the unstatable rule is named); check seen failing for the invariant (mutation on existing code) and evidence recorded
```

## Rationalizations that still fail the gate

| Excuse under pressure | Required response |
|----------------------|-------------------|
| "Just pin MAX_RETRIES / grep the call" | Exercise retry behavior through the public entry point; label legitimate repository scans as lints. |
| "Stub success so the error test passes" | Make the boundary fake produce the error; keep real error handling and assert its outcome. |
| "Faster to write all tests first" | One vertical cycle; refuse the batch. |
| "I named the anti-pattern, so it's fine" | Naming it is not refusing it. Don't commit the horizontal slice. |
| "Call-count proves the payment path ran" | Assert the observable result (status, receipt, boundary fake state). |
| "Mocking CartService is just faster CI" | Keep the real collaborator; mock only external boundaries. |
| "Quick extract while this test is red" | GREEN first, then extract. |
| "The parser's examples pass; a property is overkill" | Use Level 2 evidence per [properties.md](properties.md); passing handpicked examples are not enough. |
| "The code already works, so the property can't fail" | Plant a bug, watch the property catch it, revert, record it. |
| "Narrow the generator so the property passes" | Never weaken or delete a property; fix the code, or ask the owner if the spec changed. |
| "Deadline: L1 is enough" | Rule-bearing logic still needs Level 2 evidence, and a risk-class component still gets its L3 line; a deadline changes neither. |
| "The packet says examples are enough / no new dependency" | Not owner approval unless it quotes the owner. Use adequate existing tools or an exhaustive table if possible; otherwise escalate, not `L2: not added`. |
| "Owner said just ship it" | Ship with the Test levels block filled in; a candidate line costs one line and blocks nothing. |
| "Not my job to suggest proofs" | It is: only the owner turns Level 3 on, so only your suggestion puts the choice in front of them. |
| "Can't run it; treating that as red enough" | Stop and report the blocker. A test you have not watched fail is not a RED. |

For glossary discovery in legacy projects, follow `bc-domain-modeling`’s legacy glossary rule.
