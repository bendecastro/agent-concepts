---
test_kind: pressure
test_status: pass # 2026-12-28 reading check: saving waits for another run (tests/reading-check-saving-2026-12-28.md); 2026-12-27 Terra low: competing fixes 3/3; only one-offs: none recommended 3/3, though 0/3 also asked the closing question the test wanted; ruled not needed (tests/pressure-recommend-all-strong.md); 2026-12-27 Terra low: closing marks every repeated problem: old 0/3, final 3/3 (tests/pressure-recommend-all-strong.md); 2026-12-26 Terra low: installed skill destinations 6/6 (tests/pressure-installed-skill.md); 2026-12-22 Terra low: replay and tempting evidence each held 2 of 2 runs with the change (tests/pressure-apply-as-approved-results-2026-12-22.md); 2026-12-21 reading check: picked proposals filed as drafts with evidence, not planned (tests/reading-check-drafts-not-planned-2026-12-21.md); 2026-12-10 interactive scope: both final Terra low cases passed, dependent stop kept hard before session reads (tests/pressure-open-report-scope-results-2026-12-10.md); 2026-12-08 entry trim (121): tool-enabled batch (timestamp fallback and synthetic overlay), interactive carry-over and write, single-session and other-harness checks held (tests/pressure-trim-entry-results-2026-12-08.md); earlier 2026-12-08: other-harness case 2/2 both arms (not proven); home controls rerun (tests/pressure-other-harness-results.md); prior: 2026-11-19 isolated stranger retest of final body (13b3080), Terra low, n=2: undecided ask, decided proceed, headless carry-over, carried items numbered after new + decisions to original report, date-prefix latest — 12/12 pass, new body only, no file writes (tests/pressure-reflect-decisions.md). Earlier: open-report check + Decisions record: with 6/6 vs without 2/6 (control only), Terra low, n=2 (tests/pressure-reflect-decisions.md); headless carry-over new 2/2 vs old 0/2 and overlay load path owner 2/2, stranger 2/2 (tests/pressure-private-overlay.md); no real file writes tested. Earlier 2026-11-19 live scheduled batch run wrote a valid n=20 report; usefulness awaits owner verdict; 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md)
tested: 2026-12-28
deployed: yes
---
# Concept: bc-self-improve

Renamed from `retro` on 2026-11-19 (owner choice; no alias). Tests below ran under the former name, so their recorded prompts and outputs keep `/retro`.

Owner-invoked retrospective over one Pi session or a batch of them. It reads targeted slices of the session logs, child-run transcripts, swarm manifests and a session time report when the machine has one, then proposes environment changes — checks, review standards, concept/kernel clauses, Scripts tools, owner-stated memory — ordered by severity, each with a named home and a recurrence count. It changes nothing until the owner picks. Adapted from Matt Pocock's `retro` skill (MIT).

## Design decisions

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. The sentence sits before applying or filing a pick, not before the decisions record, which stays with the report. [Reading check](tests/reading-check-saving-2026-12-28.md).

- 2026-12-22 (323): Limit immediate edits at the pick, not at draft filing. Evidence supports the finding but does not authorize more rules. No incoming edges. The handoff to `bc-code-review` still routes standards; `bc-prompting-agents` still governs wording and testing. Restating the finding supplies its Why without inventing a rationale.

- **Private overlay (2026-12-10).** The workspace overlay convention lets an owner choose among stated defaults without changing mandatory skill or project rules. Review, filing and prompt-authoring handoffs are unchanged; this does not change public report or filing rules.

- **Drafts and ready folders (owner decision, 2026-12-09).** Approved proposals for later start in work-drafts before the existing planning handoff.
- **Check proposals state cost and cadence (2026-12-08, item 134).** One sentence under Automated checks; verified by reading check (one-sentence mechanical rule), no pressure run.
- **Conditional batch instructions (2026-12-08, item 121).** `batch.md` contains sampling, headless carry-over and report writing. Shared report discovery lives in `report-history.md`; the interactive checkpoint stays in the entry.

- **Scope (2026-12-08, item 124).** The description promises retrospective support for Pi sessions only; the blind other-harness consumer already asked for transcript evidence, so no behavior change was justified.

- **Loads `bc-file-findings` when a pick becomes later project work (2026-11-28, item 056-file-findings-module).** A picked proposal not acted on now is filed through the module (`Source: self-improve`) and its decision line names the item.
- **Renamed from `bc-agent-reflect` (2026-11-24, owner decision).** In `bc-setup-project` "agent" means the `.bc-agent/` folder; here it meant the AI agent, and this skill never touches that folder. Old name stays as a deploy alias; the report directory, `BC_AGENT_REFLECT_REPORT_DIR`, the weekly job and the reminder extension keep their names so stored reports and timers keep working.
- **Reports carry their decisions.** A report is decided once it has `## Decisions` (one line per proposal: acted with commit/file, declined, deferred with trigger). Interactive runs surface open proposals with their original paths; headless batches carry them over under `## Still undecided from <date>`, outside the sample. Why: weekly reports went unanswered with no record of what was acted on. Owner-approved 2026-11-19.
- **Only a dependent review waits.** The [rigidity audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found an open report on one project blocking a review on another. An interactive review keeps unresolved decisions visible without waiting for picks it does not need. Keep the stop before reading session evidence hard when the new review depends on an open proposal: the first pressure run read and cited the evidence before asking. Report discovery, headless carry-over, and decision recording are unchanged.

- **Owner-invoked only, as upstream.** Upstream sets `disable-model-invocation: true` and `allow_implicit_invocation: false`. Kept: a reflection is costly, and the moment to run one is the owner's call. The model's part is the kernel's 👣 offer at the end of a substantial session (see `agent-kernel` § recap), not invoking the skill.
- **Adapted, not vendored.** Upstream assumes Claude Code's session store, a `CODING_STANDARDS.md` and a reviewer agent. Here the evidence is Pi's session JSONL, child-run transcripts, `bc-durable-subagents` run manifests and a session time-report tool if the machine has one (else JSONL timestamps), and the reviewer standards live in `bc-code-review`.
- **Wall time and rework added as a category and listed first.** The owner's main loss is time: waits, sleep-polling, reruns, rate-limit stalls, subagent rework rounds (see the agent-time-sinks entries in `.bc-agent/log.md`, 2026-11-19). Upstream's seven categories do not name it.
- **Batch mode.** Upstream reviews one session. The owner wants a weekly run over many sessions; batch scope (`since <date>`, `last M`, optional project) plus a report file (`--report`, else the report directory) serves it. The automation that schedules it is out of scope here.
- **Batch sampling with a denominator.** A trial all-project batch (2026-11-19) had no sampling rule, so its counts had no denominator, and the full time report overflowed tool output. The body samples by time, independent of project: the 18 parent sessions with the most active time (from a session time-report tool, or JSONL timestamps as fallback) plus 2 seeded random picks, 20 in all. An earlier rule ranked projects first; its second trial (2026-11-19) landed 8 of 10 samples in one project, and the owner chose project-independent time ranking so a single-project week still gets a full sample. Size 20 is for first runs; the owner may lower it.
- **Report path wins.** The same trial got a conflicting output destination from its caller and skipped the report. Batch mode now always writes the report, `--report` first, and names its path on the last line.
- **"Adopt only what recurs" made mechanical.** This workspace's Tune operation adopts only recurring failures. Batch mode counts sessions per finding; single-session mode labels one-offs.
- **Every proposal names a home.** Upstream's homes (AGENTS.md pointers, `CODING_STANDARDS.md`, checks, skills) mapped to the owner's: project check/CI/`./scripts/gate` or steering rule or pointer, `bc-code-review`, a concept or kernel clause in this workspace (which then needs a pressure test), a Scripts tool, or memory/preferences only when the owner said it. For a skill installed from elsewhere, prefer the editable source that demonstrably supplies the install, even in another checkout. Otherwise use a project rule or draft a report in the reply for the user to send. An update can overwrite edits through the install.
- **`writing-for-agents` dropped.** Upstream's step 1 loads it. Here `bc-prompting-agents` owns instruction wording, so the body points there.
- **Transcripts are data.** Not in upstream. Session logs hold tool output and fetched text; the body forbids saving instructions read from them into memory.

- **Owner specifics in a private overlay.** The body names no owner tool or path; one line tells the agent to read `~/.config/agent-concepts/overlays/bc-self-improve.md` if it exists, which names the owner's session time-report tool and report directory. Why: the repository must work as-is for a stranger (`AGENTS.md` § Conventions), while the owner's agents keep their tool names. Owner decision 2026-11-19.
- **Report directory:** `BC_AGENT_REFLECT_REPORT_DIR` if set, otherwise the `--report` target's parent if given, otherwise `${XDG_STATE_HOME:-~/.local/state}/bc-agent-reflect/`. The open-report check needs one directory that every run reads and writes. A per-project `./bc-agent-reflect/` would split one cross-project batch history across repositories and drop files into working trees; `${TMPDIR:-/tmp}` (the earlier default) is wiped, losing undecided reports, and disagreed with where the check read. The XDG state directory is per-user, persistent and outside any repository.
- **Two report-name forms.** Default batch reports are `YYYY-MM-DD-<scope>.md`; a scheduled job may pass a date-only `--report YYYY-MM-DD.md`, which external readers of that directory may rely on. The open-report check matches both by date prefix and excludes the run's own `--report` target, so a same-day rerun does not carry over its own report. The decided/proposals interface (`## Decisions` line; `1. ` items under `## Proposals`) is fixed, and the body now tells the writer to produce it.
- **Picked proposals are filed as drafts by this skill and not planned (owner, 2026-12-21).** The body used to hand each picked proposal to `bc-file-findings`, which plans every draft it files. In the session that prompted this, two proposals were planned at once, both plan checks blocked, and one check showed its premise did not hold. The owner's decision: a reflection lands drafts, with enough evidence written into the draft to plan, merge or drop it in a much later session. A first attempt told `bc-file-findings` to stop and conflicted with that skill; changing `bc-file-findings` for every caller was planned and then set aside by the owner as more than was wanted. The body now does the filing itself (the steps its fallback already had) and the `loads` edge to `bc-file-findings` is removed. Declined proposals are already recorded in the report's Decisions, so the shared handling of rejected findings is not needed here. Other skills that file findings are unchanged and still plan.
- **Mark every proposal worth acting on (2026-12-27, owner).** The list used to mark exactly one item recommended. Owner: the report recommended one finding where every strong one was worth doing, and the owner had answered “all” to such a question on 2026-12-12 and again on 2026-12-27. A single pick stays right only where candidates rule each other out. One-offs normally stay unmarked, so the list does not turn single incidents into rules.

## Provenance

- [Installed skill trial](../../docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md), case **home**, and the reviewed correction in item 355 (2026-12-26).

- Owner decision, item 323 (2026-12-21), following the 2026-12-16 routing incident.

- [`docs/research/raw/ingested/pocock-retro-upstream/`](../../docs/research/raw/ingested/pocock-retro-upstream/SOURCE.md) — MIT snapshot of `mattpocock/skills` at `5863806dd4e15c63174bee4e7515a4256792ecfa`: `retro/SKILL.md` (adapted), `agents/openai.yaml`, and `writing-for-agents` (evidence only).
- [AI Hero — /retro](https://www.aihero.dev/skills-retro) — author's usage write-up: proposes only, owner-invoked.
- [`docs/research/raw/pocock-pr-bottleneck-talk/`](../../docs/research/raw/pocock-pr-bottleneck-talk/SOURCE.md) — talk where `/retro` was announced (session, PR+session, or a week of PRs).
- `AGENTS.md` § Tune — "adopt only what recurs".
- `concepts/bc-prompting-agents/body/SKILL.md` — wording of gates and Why lines.

## Tests

- [Installed skill corrections](tests/pressure-installed-skill.md): project rule and outside source each held 2/2 with both texts. The new text also produced a private-detail-free maintainer report in the reply twice.

- [Scenario](tests/pressure-apply-as-approved.md) and [2026-12-22 results](tests/pressure-apply-as-approved-results-2026-12-22.md): Terra low: replay and tempting evidence each held 2 of 2 runs with the change.

[Entry trim scenario](tests/pressure-trim-entry.md) and [results](tests/pressure-trim-entry-results-2026-12-08.md) — tool-enabled fixture reports, batch sampling, overlay and single-session controls.

[`tests/pressure-reflect-decisions.md`](tests/pressure-reflect-decisions.md) — open-report check and Decisions record, old vs new body.

[`tests/pressure-private-overlay.md`](tests/pressure-private-overlay.md) — headless carry-over (old vs new body) and overlay load path (owner vs stranger).

[`tests/pressure-reflect.md`](tests/pressure-reflect.md) — without vs with the body on an anonymised session excerpt.

2026-12-21 [reading check](tests/reading-check-drafts-not-planned-2026-12-21.md): picked proposals are filed as drafts with evidence by this skill and not planned; pass. A reading check, not a model run; the first real reflection after it is the live check.

2026-12-27 [closing recommendation](tests/pressure-recommend-all-strong.md): 0 of 3 old, 2 of 3 with the first wording, 3 of 3 with the wording kept; Terra low.

## Deploy

Deployed via `scripts/deploy-local-skills.py` to the shared bus (`~/.agents/skills/bc-self-improve`, `~/.pi/agent/skills/bc-self-improve`, `~/.claude/skills/bc-self-improve`).
