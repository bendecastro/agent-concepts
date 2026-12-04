---
test_kind: pressure
test_status: not-run # revised from calibration and blind scored run (work item 092 step 4); pressure test still to come
tested: never
deployed: no
---
# Concept: bc-usability-testing

User-invoked **agent-assisted exploratory usability review** (a friction pass). Fresh tester agents, one per persona, drive the real product build in a throwaway profile with synthetic fixtures and log friction with evidence; a separate replayer agent replays every finding in a clean run; the orchestrating session dedupes, ranks (blocking / major / minor / polish, confidence kept separate) and labels (bug / quality of life / feature request), then files through `bc-file-findings`. A scoring mode measures recall and precision against a human friction list; a calibration procedure picks models for the tester and replayer roles.

## Why

Agents that build a product rarely use it the way its owner does, so everyday friction (wrong-looking labels, extra steps, actions that fail on some rows, undo that names nothing) reaches the owner first. 2024–2026 research shows agents driving the real interface with goals, a friction log and a separate verification pass find a useful share of that friction, with many false alarms unless findings are replayed.

## Design decisions (owner-accepted design, 2026-12-03)

- **Named honestly.** Not "usability testing with users": agents are fast, know conventions and never tire, so the body says what they catch (broken flows, extra steps, unclear status, unrecoverable actions) and what stays with humans (discoverability, repeated-use annoyance, taste). Evidence: What Would GPT Click (click distributions differed in 53% of tasks; personas did not fix it), Synthetic Cognitive Walkthrough (more direct paths, fewer failure points than humans).
- **Discovery sees only the UI.** No source, hints or ground-truth list for testers; goals and success conditions, not directions; bounded steps and retries. Evidence: GUITester separates exploration from verification because goal-seeking agents work around problems.
- **Throwaway world, real build.** Real host at real sizes, synthetic fixture with edge data, never the owner's data or live writes; hidden/headless where possible.
- **Default personas to adapt**, including an *upgrader* (catches data that vanishes on upgrade) and a *constrained run* that is explicitly not a disability proxy.
- **Replay is mandatory.** A separate fresh agent, preferably a different model, replays every finding and may use source and diagnostics. Evidence: WebProber's 85% false positives without verification.
- **Revised from two real runs (2026-12-04)** on a browser-extension bookmark manager, scored against the owner's friction list (found 12 of 14, confirmed 7):
  - **Lab reference** ([lab.md](body/lab.md)): calibration missed reading progress and media previews because the fixture had none and media was offline, so the lab needs a seeded fixture with progress, media and history, a local media server, an upgrade path, tester-only commands and a replayer-only diagnostics command. Run locally: the lab holds a browser across many commands.
  - **Replayer per persona, exact steps**: a single replayer left 9 of 39 findings not fully replayed; *not fully replayed* counts as unconfirmed.
  - **Lab or fixture cause = tool artefact**: one replayer marked offline placeholders "reproduced, cause: offline lab". The stated rule caught both artefacts in the blind run. Verdicts gained *misreading* and *reproduced with differences*.
  - **Looking tasks and a manual list**: the one missed item no task touched was visual (icons); browser-level shortcuts cannot be pressed in a headless lab, so they go to a manual check list.
  - **Found versus confirmed recall** reported separately, since half the found owner items were not confirmed.
  - **Calibration as evidence, not choice**: a mid-tier model at medium reasoning found the most per step; the smallest ran out of steps and misread more; the replayer comes from another vendor than the tester.
- **Severity separate from confidence; persona agreement only orders.** From the research brief's §6 step 4. The "agreement only orders" phrasing mirrors `bc-council-find-bugs`.
- **Filing and regression tests.** Filing goes through `bc-file-findings`; confirmed deterministic bugs become regression tests.
- **Scoring mode** runs blind first and reports recall and precision before the output drives decisions (the owner's pick: draft, run blind, score, revise).
- **Models live in harness config.** The body names roles and a calibration procedure ([calibration.md](body/calibration.md)); no model ids, since models change and differ per harness.
- **User-invoked** (`disable-model-invocation: true`): a pass launches several agents and builds, so loading must not authorize it (bc-prompting-agents, "Loading is not authorization").
- Module links instead of restating: `bc-durable-subagents` (run folder, per-agent artifacts), `bc-safe-runs` (scratch and cleanup), `bc-design` (judging visual and wording findings), `bc-file-findings` (filing).

## Provenance

- Research brief, part B §§4–6 (agent-assisted usability testing, 2026-12-03; held in the owner's swarm run folder, not in this repository). Its sources:
  - [Nielsen Norman Group: Usability testing 101](https://www.nngroup.com/articles/usability-testing-101/) and [10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) — method names, heuristics.
  - [UICrit, UIST 2024](https://arxiv.org/abs/2407.08850); [Synthetic Heuristic Evaluation, 2025](https://arxiv.org/html/2507.02306v1); [GPT-4o heuristic study, 2025](https://arxiv.org/html/2506.16345v1) — screenshot critique is uneven.
  - [UXAgent, 2025](https://arxiv.org/html/2504.09407v3); [Synthetic Cognitive Walkthrough, 2025](https://arxiv.org/html/2512.03568v1); [What Would GPT Click, 2026](https://arxiv.org/html/2605.18302v1) — personas vary routes but are not representative users.
  - [WebProber, 2025](https://arxiv.org/html/2509.05197v1); [GUITester, 2026](https://aclanthology.org/2026.findings-acl.946/); [UXBench, 2026](https://arxiv.org/html/2606.16262v1) — interaction finds real issues; replay separates them from harness artefacts.
  - [KLPEG](https://www.jstage.jst.go.jp/article/transinf/advpub/0/advpub_2025KBP0004/_article/-char/en); [Artificial vs Hypothetical Experience in Playtesting](https://doi.org/10.1080/10447318.2025.2587239); [data-grounded persona preprint, 2026](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6432686) — coverage versus experience in games.
- Owner-accepted design from the bc-grilling session on the owner's friction list for their own product, 2026-12-03 (work item [092-agent-usability-testing](../../work/2-active/092-agent-usability-testing.md)). The owner's own product is the first target; the body stays product-agnostic.
- Calibration and blind-run scores, lab operator notes, tester guide and replay logs from the first two runs, 2026-12-04 (held in the owner's swarm run folder, not in this repository; they name the owner's product).
- [bc-prompting-agents](../bc-prompting-agents/body/SKILL.md) — rule-plus-why phrasing, loading-is-not-authorization gate.
- [bc-find-bugs](../bc-find-bugs/body/SKILL.md) — confirmed versus suspected split, report-then-file shape.

## Tests

[`tests/scenarios.md`](tests/scenarios.md): pressure scenarios attacking the replay (including the lab-cause artefact rule), blind-tester, throwaway-profile and evidence gates. Not run yet.

## Deploy targets

Not deployed. When deployed: the shared skill bus via `scripts/deploy-local-skills.py`.
