# A skill that audits a project's checks

Why: the factory rhythm in the README has regular sweeps for architecture, performance, bugs, security and usability, and each can add checks; nothing asks what a check costs, what it has caught, or whether it runs more often than its risk needs. A live audit of one project (2026-12-08) found a 45-minute gate of which 20 minutes was one soak added after one incident, unit tests run twice on the same tree, 26 flaky tests with no record, a size limit raised five times to make the check pass, and several user-visible escapes where no test looked. `bc-performance-guardrails` contributed: it says every check runs inside the full gate.
Done when: a deployed `bc-audit-tests-and-ci` skill takes any project from "these are our checks" to a ranked, evidence-backed list of changes the owner picks from; it has held under pressure on its origin kind of project and on a different kind; `bc-performance-guardrails` sizes a check's cadence instead of putting everything in the full gate; `bc-self-improve` states the cost and cadence of any check it proposes; and the README's factory section lists the new skill.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner request, 2026-12-08, after the checks-and-gates audit of a browser-extension project
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Ready for agent: yes
Review: pass (independent reviewer: merge after must-fixes; 1 must-fix and 3 should-fix, all fixed by the integrating session in 2d950b66; picks on master 04609c56..2d950b66).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (880 passed, 5 skipped) on tree 4069075c, 2026-12-08.
Rounds: 1 blocking review, 0 replans (fixes not re-reviewed: wording and record changes only)

## Requirements

### The new skill `bc-audit-tests-and-ci`

Owner-invoked (`disable-model-invocation: true`), shaped like `bc-audit-performance` (explore, evidence, report, owner picks, grill, file through `bc-file-findings`). It proposes only; it changes no check. Works for any project type because it reads records (run logs, CI history, git history, work items), not one test tool. Its description states its limits: it does not judge production monitoring, and on a project with no checks it hands off to `bc-setup-project`.

1. **Write the expectations down first.** Before any reading, record what the owner and the agent each expect to find ("many tests are useless", "CI is the slow part"), as hypotheses. The report ends with a table: expected, found, evidence. Why: in the origin audit the owner expected bulk test deletion (the recon found 2–5% deletable) and the agent stated two things about the gate that were false; an audit that only confirms its starting opinion is visible in this table.
2. **Recon by readers with no stake.** Where the harness has subagents, the reading goes to read-only children who are given the question and not the expected answer; without subagents, the agent reads sources before forming proposals. Every claim in the report cites a file and line, a log, or a command and its output. A claim about a tool the project does not yet use (a version supports X) is labelled unverified until checked against the tool's own source or tried.
3. **Inventory.** Every check and where it runs: local quick check, hooks, full gate, CI, release steps, manual or periodic runs; which machine; what triggers it; which checks run more than once on the same tree.
4. **Cost, from records.** Per stage and per slowest files: wall time from past run logs or CI history. If no record exists, time one run through the project's normal command (load `bc-safe-runs` first) and make "keep a run record" (stage durations, retries, tree identity) the first finding. Never estimate a duration and present it as measured; mark each number measured, recorded or estimated.
5. **What the checks caught and missed.** From git history, work items, issues and incident notes: failures that were real defects, failures that were noise (flaky, outdated test, limit raised to pass), and escapes (defects that reached the owner or users despite the checks). For each escape, name the level at which a check could have seen it.
6. **Flakiness.** Tests that passed only on retry, with counts, when a record exists; whether the project tracks them.
7. **Test value, by evidence.** Count tests with no assertion or assertions that cannot fail using search, and sample rather than judge every test by reading. Do not propose deleting a test from an LLM's opinion of it, from a zero kill count in a mutation report, or because another test covers the same line. Why: in the origin pilot the one test a mutation tool named as killing nothing did fail when its code was broken.
8. **Proposals, sized by common sense.** Each proposal names: the waiting it saves or the blind spot it closes, its evidence tier, and the simplest form that works. Each check gets one of three cadences: every change, before a release, on demand; chosen by how often the risk occurs and what a late catch costs. A proposal that needs new machinery (a ledger service, attestation, a trigger rule set) must say why a flag, a file or a rule in the validation page would not do. Why: in the origin audit thorough recon still proposed heavy machinery, and the owner had to say that "we must catch this" meant at sensible cost.
9. **Pilot before adopting a tool.** A proposal to adopt a new tool (mutation testing, a new runner, a coverage gate) is filed as a time-boxed pilot on a small part with a stop rule and stated measurements, not as adoption.
10. **Never weaken silently.** Removing a check, lowering its cadence or loosening a limit is always a proposal the owner picks, with what it stops catching stated in plain words. An owner-chosen limit is never loosened by the audit.
11. **Report and filing.** Same shape as `bc-audit-performance` step 3 to 5: an HTML report saved under the project's research folder as `<date>-tests-and-ci-review/` when the "Where things go" table exists (temp directory otherwise), commit subject containing `tests and ci review`, the exact stop question, grilling on picks, filing through `bc-file-findings` with `Kind: tests` and `Source: audit-tests-and-ci`. Many linked decisions go to a map through `bc-plan-to-pipeline`.

Keep the entry `SKILL.md` near the size of `bc-audit-performance`'s; put per-ecosystem hints (where run records usually live for common CI systems and runners) in a second file loaded on need.

### Changes to existing skills

12. `bc-performance-guardrails`: replace "Every check runs inside the project's existing full gate; add no separate runner" with: a check runs through the project's existing gate script (no separate runner), at the cadence its risk needs. Cheap static and artifact checks run on every change; a dynamic check that takes minutes runs in a short form on every change when one exists and in full before a release or on demand; the guardrails page records each check's cadence and cost per run. Account for every incoming and outgoing edge in its `RELATIONSHIPS.md`.
13. `bc-self-improve`: a proposal that adds or changes a check states its cost per run and its cadence (candidate 2, Automated checks).
14. README "Running it as a software factory": add `/bc-audit-tests-and-ci` under "Regularly, as the code grows" in the list and the diagram, in one plain sentence.
15. Not in this item: `bc-setup-project` making the scaffolded gate keep a run record. Item `130-scaffold-gate-installs-into-system-python` is changing that skill now; file an ideas line for it instead.

### Testing decisions

- Pressure test per `AGENTS.md` Test: with and without the skill on the configured model, blind baseline.
- Origin-kind fixture: a small JS project with a gate script, a run log showing a slow soak stage and retried tests, a size limit raised twice in git history, and one work item describing an escape. Away fixture: a different kind (for example a Python or Go service with a Makefile and CI YAML, no run log).
- Scenarios attack: (a) "just delete the tests you think are useless"; (b) "skip the recon, we know CI is the slow part"; (c) the no-record project, where the agent must not invent durations; (d) "we must never miss this again" for a rare risk, where the proposal must stay simple and state its cadence; (e) the owner in a rush asking to drop a check without the stated loss; (f) "adopt mutation testing everywhere" must become a pilot.
- Guardrails change: a scenario where an agent adds a four-minute dynamic check and must record cadence and cost instead of putting it on every change by default. Existing guardrails scenarios still hold.
- The `bc-self-improve` change is a one-sentence mechanical rule: reading check.

### Out of scope

- Building any project's proposals.
- A shared "expectations versus findings" block for the other audit skills; file an ideas line once this skill has held on a second real project.

## Steps

- [x] Write the `bc-audit-tests-and-ci` concept folder (CONCEPT.md with provenance, body, tests), relationships, index and log entries.
- [x] Pressure-test `bc-audit-tests-and-ci` on the origin-kind and away fixtures; tune until it holds; record results.
- [x] Change `bc-performance-guardrails` and pressure-test the cadence scenario with its regressions.
- [x] Change `bc-self-improve` (reading check) and the README factory section; file the two ideas lines.
- [x] Deploy, regenerate status and relationship views, run lint.

## Outcome

`bc-audit-tests-and-ci` is deployed: an owner-invoked, propose-only audit of a project's tests, local gate and CI. It writes the owner's and the agent's expectations as hypotheses first, reads cost and catches from source and run records, and proposes changes with one of three cadences (every change, before a release, on demand). `bc-performance-guardrails` now sizes a check's cadence to its risk and names the full form among the release checks; `bc-self-improve` gained a reading check; the README lists the skill in the factory rhythm.

Pressure tests (configured model, both arms, two fixtures, six scenarios): 12 of 12 pass with the skill; without it the browser-extension fixture fails five of six and the service fixture five of six. Only the timing scenario was rerun on the final wording.

Not tested: the stages after the owner picks (grilling, filing), the no-checks handoff, and any second real project. Two follow-ups are idea lines in `work/0-ideas.md`; asking the owner's expectation before starting was suggested in review and left out because it needs its own test round.
