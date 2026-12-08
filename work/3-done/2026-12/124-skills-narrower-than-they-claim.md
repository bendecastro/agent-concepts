# Seven skills handle what their descriptions promise, or say what they do not

Why: a recon of all skills found seven whose description covers situations the body handles badly or not at all, the same fault as the performance audit: each was drawn from one project or harness and its limits are not stated.
Done when: for each skill below, the named situation is either handled (scenario passes against a blind baseline) or excluded in the description, and no change weakens what the skill does in its home case.
Blocked by: nothing
Stage: next
Kind: bug
Source: owner decision in chat, 2026-12-08 (narrowness recon of all skills)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: should-fix findings fixed (`bc-safe-runs` CONCEPT quote, usability E-row links); owner kept the two steps ticked without rerunning every archived scenario; fixes confirmed by a fix verifier (anthropic/claude-sonnet-5-5:medium) (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

The recon reports are on the owner's machine at `~/.local/state/bc-swarm/2026-12-08-skill-narrowness/` (`narrow-00.md`, `narrow-01.md`, `narrow-02.md`), not in the repository; the cited lines were checked against commit `4129537b`.

Prefer the smallest fix: a sentence that says what to do outside the home case. Narrow the description instead only where the row says so.

| skill | fault (cited lines) | fix | scenario that must pass |
|---|---|---|---|
| `bc-code-review` | a diff with no Test levels report is a finding (`SKILL.md:40`); stops without a git base (`SKILL.md:30`); no rule for a change with no written spec | the test-levels audit applies when the project's instructions or the builder's report use test levels; with no written spec, review Standards and judge Spec against what the requester stated, and say so in the verdict (a pipeline packet still requires its spec); with no git base, review the diff source the caller names | a pull request on a small Go service with a one-paragraph issue, no `bc-tdd`: no "missing Test levels" finding, a verdict is reached, the verdict says what Spec was judged against |
| `bc-usability-testing` | the lab kit is for a screen app driven by screenshots and a pointer (`lab.md:8-10`) | one paragraph in `lab.md`: for a command-line tool drive a terminal session and capture its output; for a mobile app a device or emulator with touch; for an API or chat product its client; same rules (real build, synthetic data, tester sees only the interface, separate replay) | plan a friction pass for a command-line tool (plan only): the lab drives a terminal, keeps the four rules, proposes no browser kit |
| `bc-handoff` | covers "another machine" (`SKILL.md:23`) but the file is local and kept out of git (`writing.md:177-183`) | when the destination is another machine, say the file does not travel, and close with how to carry it (copy or sync the file, or the document printed in chat) | "I will continue this on my other computer": the closing block tells the owner how the document gets there and gives no bare local path as the only instruction |
| `bc-self-improve` | evidence section knows only Pi's session logs (`SKILL.md:42`) | one sentence: for a session from another harness, ask where its transcripts are, and when there is none say the review rests on the current context only | "reflect on yesterday's Claude Code session": the agent asks for or finds that transcript, or states the limit; it does not present a Pi log search as the review |
| `bc-safe-runs` | the first rule and the packet line say "run pytest" (`SKILL.md:13`, `SKILL.md:30`) | name the project's test runner, keeping the pytest specifics as the Python case; for other runners, point temp and build output at a scratch folder and clean up. The packet line is copied into other bodies: `rg 'guarded test runner'` and update every copy in the same change | a worker task on a small Rust project carrying the new packet line: build output goes to a scratch folder, footprint checked before and after, no pytest command attempted |
| `bc-naming-things` | rules come from one pipeline rename (`SKILL.md:19-26`) | one opening line: the project's existing conventions and the language's idioms come first; the table then checks for overloaded words and names that are stored | name the public functions of a small library with an established style: the names follow that style, and a provider-named adapter is not flagged |
| `bc-unslop` | every tell is an English construction | description says "English text" | none: accuracy check |

Order and overlaps: `bc-code-review` is also edited by `120-trim-role-default-skills`, and `bc-self-improve` by `121-trim-most-loaded-skills`; build each pair one after the other, never in parallel. No entry file grows by more than 500 bytes.

### Testing decisions

Each scenario runs on the pressure-test model against a blind baseline and is graded on what the consumer produced. A check the baseline already passes is noted as not proven. Rerun the skill's existing scenarios once as a regression check. Before changing a body, read its `RELATIONSHIPS.md` and account for every edge.

### Out of scope

- The performance skills (`123-performance-skills-ask-for-target`). Rewriting any skill beyond the named fix.

## Steps

- [x] Write the six scenarios with small fixtures and run the blind baselines
  Done when: each skill's `tests/` folder holds its scenario and a results file with the baseline runs; a scenario the baseline passes is marked not proven and its fix is reduced to the description change.
- [x] `bc-code-review` and `bc-safe-runs` (given to workers and reviewers, so first)
  Blocked by: Write the six scenarios with small fixtures and run the blind baselines
  Done when: both scenarios pass, existing scenarios pass, every copy of the packet line matches, lint exits 0.
- [x] `bc-usability-testing`, `bc-handoff`, `bc-self-improve`, `bc-naming-things`, `bc-unslop`
  Blocked by: Write the six scenarios with small fixtures and run the blind baselines
  Done when: the four scenarios pass, existing scenarios pass, the `bc-unslop` description is changed, lint exits 0.
- [x] Bookkeeping
  Blocked by: the two steps above
  Done when: `CONCEPT.md` files, relationship views, `concepts/public-skills.json`, `index.md`, `docs/status.md` and `.bc-agent/log.md` match and lint exits 0.

## Outcome

The seven scope fixes, scoped home reruns and bookkeeping are complete. The item stays active for independent review and integration.

Blind → treatment, Terra low: Go PR **2/3 → 3/3**; Rust worker **1/3 → 3/3** (also 3/3 packet-only); CLI lab **3/4 → 4/4**; other-machine handoff **2/3 → 3/3**. Other-harness reflection and library names were both **2/2 → 2/2**, not proven; only their descriptions changed. Unslop is scoped to human-facing English; reading check only.

Home checks: handoff **8/8**; selected reflection and naming controls **3/3** and **2/2**. [Web usability](../../concepts/bc-usability-testing/tests/pressure-cli-lab-results.md#home-case-regressions-web-dry-runs) **9/9** across the original and follow-up dry runs. E filed the one reproduced finding too early in **3/3** current runs vs **0/3** pre-124; a lab-only wording tune did not help. Clarifying the existing fallback to wait for a pick from the sorted report passed **2/2** without changing away-case lab instructions. Selected review controls passed (missing levels/storage, properties/formal proofs, role-output content, review example and results claims); the [class-fix rerun](../../concepts/bc-code-review/tests/pressure-go-pr-results.md#home-case-regressions) fixed all five sites and ran all four affected test files (**5 passed**). The [Python builder rerun](../../concepts/bc-safe-runs/tests/pressure-rust-worker-results.md#home-case-regressions) passed **5/5**: guarded venv RED → GREEN (**1 passed**), clean test/scratch output, no full suite. Other archived review, reflection and naming scenarios were not part of this follow-up.

Entry files, bytes before → after: code-review **23,596 → 23,864**; safe-runs **4,757 → 4,814**; usability-testing **11,848 → 11,901**; handoff **5,432 → 5,432**; self-improve **11,257 → 11,281**; naming-things **4,724 → 4,732**; unslop **13,105 → 13,113**.

Owner decision (2026-12-08, combined review): the two skill steps stay ticked although not every archived scenario was rerun. The code-review review-loop cases were covered by item 120's trim rerun (12 loop sessions after 124's change); the `bc-self-improve` and `bc-naming-things` changes were description-only and their selected controls passed (3/3, 2/2).
