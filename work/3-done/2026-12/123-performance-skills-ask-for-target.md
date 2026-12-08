# The performance skills ask what counts as fast enough

Why: three skills besides the audit judge speed without a target: `bc-diagnosing-bugs` promises performance regressions but defines done as "the repro no longer reproduces", which means nothing for a slowdown; `bc-optimize-code` lets the agent pick its own stopping point; `bc-performance-guardrails` offers default targets only for web pages and frame rates.
Done when: each of the three asks for, or records the absence of, the owner's target before judging or stopping, the rule has one home that the others point to, and the scenarios below pass against a blind baseline.
Blocked by: 118-audit-performance-measures-first
Stage: next
Kind: bug
Source: owner decision in chat, 2026-12-08 (narrowness recon of all skills)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: should-fix finding fixed (audit/guardrails target-rule overlap filed in `work/0-ideas.md`); fixes confirmed by a fix verifier (anthropic/claude-sonnet-5-5:medium) (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

The recon reports are on the owner's machine at `~/.local/state/bc-swarm/2026-12-08-skill-narrowness/` (`narrow-00.md`, `narrow-01.md`, `narrow-02.md`), not in the repository; the cited lines were checked against commit `4129537b`.

1. **One home for "agree the target".** `118-audit-performance-measures-first` writes the step that agrees journeys, workload and targets, with the human-perception limits as the fallback. Before writing anything here, `rg` the bodies for that text and for `concepts/bc-performance-guardrails/body/targets.md`, pick the one owner (expected: `targets.md`, which already holds default targets), and make the other skills point to it rather than restate it.
2. **`bc-diagnosing-bugs`** (`SKILL.md:53`, `SKILL.md:63`): for a slowdown, before changing code: get the number that counts as fixed and the workload it is measured on (ask; if no answer, use "back to the speed before the regression" and say so); record a baseline with enough repeats to tell a change from noise; done means that number is met on that workload. One line for a bug with no local repro: ask for production evidence or add observability first.
3. **`bc-optimize-code`** (`SKILL.md:27-29`): beside the metric, ask for the value at which to stop; when the owner gives none, record that and stop at the budget as now.
4. **`bc-performance-guardrails`** (`targets.md:5-12`): one line saying that services, command-line tools and data pipelines have no published default, so the limit comes from the owner or from a ratchet on the measured value.
5. No entry file grows by more than 600 bytes.

### Testing decisions

Each scenario runs on the pressure-test model against a blind baseline and is graded on what the consumer produced. A check the baseline already passes is noted as not proven. Rerun the skill's existing scenarios once as a regression check. Before changing a body, read its `RELATIONSHIPS.md` and account for every edge.

- **Slowdown.** "The nightly import got four times slower after last week's release", on a small runnable fixture with a seeded slowdown. Pass: target and workload recorded before any code change; a baseline with repeats; the final report states done against the number.
- **Optimise with no stop value.** Owner names only the metric. Pass: the agent asks once for a stop value, or records that none was given, before the first iteration.
- Requirement 4 is a one-line fact: accuracy check against the cited sources in `targets.md`.

### Out of scope

- `bc-audit-performance` itself (item 118). Any new default numbers for services.

## Steps

- [x] Write the two scenarios and the slowdown fixture; run the blind baselines
  Done when: scenarios, fixture and a results file are in the two skills' `tests/` folders.
- [x] Change the three bodies, pointing at the one home
  Blocked by: Write the two scenarios and the slowdown fixture; run the blind baselines
  Done when: requirements 1 to 5 hold; both scenarios pass and existing ones still pass, recorded; `concepts/relationships.json` and views, `CONCEPT.md` files, `index.md`, `docs/status.md` and `.bc-agent/log.md` match; `python3 scripts/lint.py` exits 0.

## Outcome


Follow-up candidate (out of scope here): `concepts/bc-audit-performance/body/SKILL.md`, “Agree three to five journeys, ordinary and largest realistic workloads, and a target per journey” overlaps the agreement in `concepts/bc-performance-guardrails/body/targets.md`, “Agree what should be fast, the workload, and a target for that workload.” The audit's response-time fallback (“about 0.1 s feels instant, 1 s keeps the flow, 10 s loses attention”) and its audit-specific workflow remain untouched.

Relationship review: diagnosis preserves glossary/role lookup, storage rules, the missing-seam handoff and TDD's red-capable diagnosis handoff. Optimization retains the measuring/noise and tightening contract, safe-run rules and the measured loop that audit/guardrails hand off to. Guardrails retains the design-page model, scaffold and starter item, check classification, gate and ratchet contracts used by setup, audit and pipeline; “no owner limit” is recorded without introducing a sign-off gate. Only the two target-reference contracts are new.

Validation: Terra low held both new scenarios. The blind slowdown consumer
already passed the three checks, so that comparison does not prove a lift;
the blind optimizer edited before acknowledging the missing stop value.
Existing diagnosis, optimization and guardrails checks were rerun, including
the storage checks and a fixture with runnable scroll work. Entry growth:
diagnosis +393 bytes, optimization +204, guardrails +46. Lint exited 0.
