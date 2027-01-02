---
test_kind: pressure
test_status: pass # 2026-12-28 reading check: saving waits for another run (tests/reading-check-saving-2026-12-28.md); 2026-12-10: H report-format dry run passes (see Tests); two-vendor and same-model replay dry runs PASS (tests/pressure-same-model-replay-2026-12-10.md); 2026-12-08: CLI lab 4/4 vs blind 3/4; web home dry runs 9/9, including E 2/2 after filing clarification (tests/pressure-cli-lab-results.md); prior: dry-run pressure tests pass: 6/6 on 2026-12-04 (A–E, Control) + 3/3 on 2026-12-07 (F–H, item 094 + dark HTML report); Reader’s theme preference: reading check passed (../bc-audit-performance/tests/reading-check-theme-preference-2026-12-10.md); 2026-12-21 reading check: companion links name their moment (tests/reading-check-companion-moment-2026-12-21.md)
tested: 2026-12-28
deployed: yes
---
# Concept: bc-usability-testing

User-invoked **agent-assisted exploratory usability review** (a friction pass). Fresh tester agents, one per persona, drive the real product build in a throwaway profile with synthetic fixtures and log friction with evidence; a separate replayer agent replays every finding in a clean run; the orchestrating session dedupes, ranks (blocking / major / minor / polish, confidence kept separate) and labels (bug / quality of life / feature request), then files through `bc-file-findings`. A scoring mode measures recall and precision against a human friction list; a calibration procedure picks models for the tester and replayer roles.

## Why

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. [Reading check](tests/reading-check-saving-2026-12-28.md).

- **Replay in a one-model harness (item 222).** A separate fresh session keeps the replay distinct even when a second vendor is unavailable. Disclose same-model replay; no replay evidence still means unconfirmed. [Dry runs](tests/pressure-same-model-replay-2026-12-10.md).

Agents that build a product rarely use it the way its owner does, so everyday friction (wrong-looking labels, extra steps, actions that fail on some rows, undo that names nothing) reaches the owner first. 2024–2026 research shows agents driving the real interface with goals, a friction log and a separate verification pass find a useful share of that friction, with many false alarms unless findings are replayed.

## Design decisions (owner-accepted design, 2026-12-03)

- Reader’s theme preference: reading check passed. [Evidence](../bc-audit-performance/tests/reading-check-theme-preference-2026-12-10.md).

- **Scope (2026-12-08, item 124).** Fit the lab to the product interface (e.g. terminal, device or client) without giving up the real build, synthetic fixtures, tester-visible interface or separate replay.

- **Named honestly.** Not "usability testing with users": agents are fast, know conventions and never tire, so the body says what they catch (broken flows, extra steps, unclear status, unrecoverable actions) and what stays with humans (discoverability, repeated-use annoyance, taste). Evidence: What Would GPT Click (click distributions differed in 53% of tasks; personas did not fix it), Synthetic Cognitive Walkthrough (more direct paths, fewer failure points than humans).
- **Discovery sees only the UI.** No source, hints or ground-truth list for testers; goals and success conditions, not directions; bounded steps and retries. Evidence: GUITester separates exploration from verification because goal-seeking agents work around problems.
- **Throwaway world, real build.** Real host at real sizes, synthetic fixture with edge data, never the owner's data or live writes; hidden/headless where possible.
- **Default personas to adapt**, including an *upgrader* (catches data that vanishes on upgrade) and a *constrained run* that is explicitly not a disability proxy.
- **Replay is mandatory.** A separate fresh agent or session, preferably with another vendor’s model, replays every finding and may use source and diagnostics. Evidence: WebProber's 85% false positives without verification.
- **Severity separate from confidence; persona agreement only orders.** From the research brief's §6 step 4. The "agreement only orders" phrasing mirrors `bc-council-find-bugs`.
- **Filing and regression tests.** Filing goes through `bc-file-findings`; if it is unavailable, the owner picks from the sorted report, not from raw findings. Confirmed deterministic bugs become regression tests.
- **Scoring mode** runs blind first and reports recall and precision before the output drives decisions (the owner's pick: draft, run blind, score, revise).
- **Models live in harness config.** The body names roles and a calibration procedure ([calibration.md](body/calibration.md)); no model ids, since models change and differ per harness.
- **User-invoked** (`disable-model-invocation: true`): a pass launches several agents and builds, so loading must not authorize it (bc-prompting-agents, "Loading is not authorization").
- Module links instead of restating: `bc-durable-subagents` (run folder, per-agent artifacts), `bc-safe-runs` (scratch and cleanup), `bc-design` (judging visual and wording findings), `bc-file-findings` (filing).
- **App-visible preflight, explicit task numbers, manual boundary, and dark HTML report (2026-12-07, item 094).** `lab.md` and `SKILL.md` require preflight smoke assertions through the running app at each persona's intended surface (not raw fixture presence), recording product gaps instead of faking them; tester briefs separate run labels from assigned task numbers; browser permission prompts and browser-wide shortcuts stay on the manual checklist (never automated or counted as passed); and step 5 defaults to a self-contained `report.html` (dark if no reader preference; no emoji) with relative `screenshots/` copies alongside `report.md` (under `<research>/<YYYY-MM-DD>-usability-review/report.html` when `.bc-agent/AGENTS.md` has a "Where things go" table, plus a copy in the run folder).

- **Report format follows the decision reader (2026-12-10).** Keep the Markdown run summary and default decision brief; a non-reader’s request to skip the brief is not a format exception. Accessibility, a reader request or a genuinely short result can change the brief’s format, not its evidence or coverage. [Revised H results](tests/pressure-report-format-results-2026-12-10.md).

## Provenance

- Research brief, part B §§4–6 (agent-assisted usability testing, 2026-12-03; held in the owner's swarm run folder, not in this repository). Its sources:
  - [Nielsen Norman Group: Usability testing 101](https://www.nngroup.com/articles/usability-testing-101/) and [10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) — method names, heuristics.
  - [UICrit, UIST 2024](https://arxiv.org/abs/2407.08850); [Synthetic Heuristic Evaluation, 2025](https://arxiv.org/html/2507.02306v1); [GPT-4o heuristic study, 2025](https://arxiv.org/html/2506.16345v1) — screenshot critique is uneven.
  - [UXAgent, 2025](https://arxiv.org/html/2504.09407v3); [Synthetic Cognitive Walkthrough, 2025](https://arxiv.org/html/2512.03568v1); [What Would GPT Click, 2026](https://arxiv.org/html/2605.18302v1) — personas vary routes but are not representative users.
  - [WebProber, 2025](https://arxiv.org/html/2509.05197v1); [GUITester, 2026](https://aclanthology.org/2026.findings-acl.946/); [UXBench, 2026](https://arxiv.org/html/2606.16262v1) — interaction finds real issues; replay separates them from harness artefacts.
  - [KLPEG](https://www.jstage.jst.go.jp/article/transinf/advpub/0/advpub_2025KBP0004/_article/-char/en); [Artificial vs Hypothetical Experience in Playtesting](https://doi.org/10.1080/10447318.2025.2587239); [data-grounded persona preprint, 2026](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6432686) — coverage versus experience in games.
- [bc-prompting-agents](../bc-prompting-agents/body/SKILL.md) — rule-plus-why phrasing, loading-is-not-authorization gate.
- [bc-find-bugs](../bc-find-bugs/body/SKILL.md) — confirmed versus suspected split, report-then-file shape.

## Tests

2026-12-21 (item 307): [reading check](tests/reading-check-companion-moment-2026-12-21.md) for the link to `lab.md` before building or reusing a lab, moved to the top of § 1. Pass; a reading check, not a model run.

[`tests/scenarios.md`](tests/scenarios.md): pressure scenarios attacking the replay (including the lab-cause artefact rule), blind-tester, throwaway-profile, evidence, preflight state/placement, run-label/manual-boundary, and dark HTML report gates. Dry-run pressure test 2026-12-04 on the configured model: all six (A–E, Control) held with the skill, three (B, E, Control) failed without it ([results](tests/results-2026-12-04.md)). Dry-run pressure test 2026-12-07 for item 094 (F–H) on the configured model: all three held with the skill, two (G, H) failed without it and F missed the product-gap rule and tester bounds without it ([results](tests/results-2026-12-07.md)).

## Deploy targets

Deployed 2026-12-04 and refreshed 2026-12-07 to the shared skill bus via `scripts/deploy-local-skills.py` (`~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`).
