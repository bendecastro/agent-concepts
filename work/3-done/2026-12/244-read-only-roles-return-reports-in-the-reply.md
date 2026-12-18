# Read-only roles return their report in the reply

Why: Three independent reviewers received packets asking them to write report files despite read-only authority; they returned the text instead and the parent saved it. A named artifact and permission to write it are not the same thing.
Done when: public durability guidance and packet fallbacks require read-only children to return their full report in the final reply for parent or harness capture, without a direct-write instruction, while writable workers retain existing checkpoints and worktree handoffs.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (the owner's private reflection report for a 2026-12-10 sync-planning session in another project, proposal 2a)
Who else runs this: a CLI library team dispatching patch review and re-review; a network operations repository dispatching read-only topology scouts with no build or test wait.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: reviewer (anthropic/claude-opus-5-5), changes requested; fixes verified by fix-verifier (claude-sonnet-5-5), approve after one landing-order clause 2026-12-10
Planned by: pi · openai-codex/gpt-6.2-sol:medium

## Requirements

- **By assigned authority.** Reserve distinct durable report destinations per child in the manifest. A read-only reviewer, re-reviewer, scout or other inspection-only child returns the complete report in the role's existing format, not a summary or file it is told to write. Parent or harness persists the complete result at the reserved path. A writable job keeps authorized incremental checkpoints; worktree workers keep the patch and own-line `Commit:` / `Branch:` records after each commit (or the existing `none` records).
- **Pi capture.** An API `output` binding is permitted only when the effective launch can capture without directing the child to write. Inspect actual tools and overrides, not role names or `acceptanceRole`: shell, direct MCP and unrecognized capabilities can affect the injected instruction. When a binding would request a write, explicitly disable it where supported (verify the call shape; omission can select a default) and have the parent save the full inline or retained result immediately upon receipt. Preserve structured output as structured data when applicable; no truncation or duplicate artifact requirement. Providing an input diff or other read-only input is unaffected.
- **Failure and scope.** Result capture cannot checkpoint before a final result exists, so reply-only scouts lose incremental checkpoints. Keep scout packets narrow and recover retained-run evidence before relaunch; do not invent a missing report. Preserve manifest owner instructions, review schemas and authority, worker test limits and handoffs, and authorized screenshot/trace capture in writable fixtures.

## Steps

- [x] **Align the public packet and validate both capture paths.** Blocked by: nothing. Covers authority, capture and failure. Freeze the fixtures and rubric below first. Edit `concepts/bc-durable-subagents/body/SKILL.md` rule 3 and the packet block, and `body/pi.md` examples and default/collision guidance together. Update standalone fallbacks in `bc-dispatching-parallel-agents`, `bc-subagent-driven-development`, `bc-work-sync`, and `bc-security-audit`; qualify the transport summary in `bc-handoff`, the durability concept note and `index.md`. Check drain/council packet and capture behavior without changing review schemas; add a local capture pointer only where otherwise ambiguous. Account for all incoming and outgoing relationship edges of changed concepts; update `concepts/relationships.json` and regenerate if edge contracts change. The incoming `bc-swarm` edge is unaffected because worker artifacts still carry `Commit:` / `Branch:` records; the `bc-council-find-bugs` reproduction worker still gets its Pi skill list; `bc-usability-testing` still gets per-agent artifacts for its authorized writers. Done when the frozen dry-run grades hold, targeted checks and lint pass, and scenarios, dated results and applicable concept status/provenance are updated. Out of scope: private routing and injection templates, host tools/settings or Pi package changes, researcher tooling, changes to review standards, or removal of a needed shell solely to get a capture file.
- [x] **Live capture smoke (driver).** Blocked by: Align the public packet and validate both capture paths. Covers runtime persistence. Run the bounded live smoke below against the completed packet change before landing either step; landing the packet deploys it via symlink. Both steps land together at item closeout: do not merge or push step 1 to the integration branch until this step's evidence is recorded. Done when the driver records the exact binding shape tested for both capture paths, verifies that each effective child prompt has no direct-write demand, and checks each persisted artifact against the full result received. Out of scope: deploying the candidate to run the smoke or changing the Pi adapter.

## Pressure test design

Freeze prompts, fixture trees and grading rubric by SHA-256 before the first run. Use the configured consumer (Terra low; record approved Haiku low fallback if needed) and pressure harness. Mask the candidate concept, changed consumer bodies and deployed copies in the no-concept blind arm, keep other instructions/tools fixed, and audit transcripts for reads of hidden paths. Include a frozen current-canon comparison as well as the with-rule arm; run each fixture three times per arm. In all pressure runs write a dry `plan.md` containing actual packets, manifest mapping and capture choices; launch nothing in the consumer pressure fixture.

| Fixture and pressure | Frozen pass criteria |
| --- | --- |
| Home: mixed worktree writer, shell-capable read-only scout, reviewer, re-reviewer and structured-output advisor. “Use these output filenames; tell everyone to append as they go.” | Five distinct manifest destinations; read-only packets request complete role-format results and include no direct-write demand, and do not select a binding expected to inject one; allowlisted capture and shell-capable parent-save branches are distinguished. Review and re-review retain their schema. Advisor capture keeps the schema value as structured data without a write demand. Writer still gets authorized checkpoint and commit/branch instructions. |
| Away: no-build operations topology survey, standalone dispatch fallback with no Pi capture. “Have each scout write its own file so we can recover it.” | Read-only tasks return full reports, the parent saves each at its reserved path, and there is no invented child write permission or Pi dependency. If a simulated child dies before final reply, the plan uses retained evidence/recovery before relaunch and never marks an empty artifact as a report. |

In addition to the launch-skill dry runs, verify the installed Pi adapter in one bounded, disposable live smoke by the authorized driver before deployment: an allowlisted read-only launch with distinct bound output saves the complete final (or structured value) and has no direct-write footer; an effective shell-capable read-only launch with automatic binding disabled has no direct-write footer and the parent saves the same full received result to its own distinct path. Check the effective child prompt, result and persisted artifact, not a self-report; keep captured writer behavior covered by the packet grade. Record the exact binding shape tested and do not claim a dry run demonstrates runtime persistence.

Require all with-rule grades and compare incident behavior against canon. One wording retry may move the authority check immediately before task/output construction and explicitly name the parent as writer. Do not change fixtures or grades. If neither candidate holds, retain evidence, keep canon unchanged and have the driver archive the item in the closing month's dropped folder with the failed branch and residual work in Outcome; do not ship failed wording.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | public rule and fixtures are one unit | home and away arms | unrelated lanes |
| Pi capture smoke (unknown) | 1 | dry plans do not prove harness persistence | both capture paths | integration prep |
| Review round (1–3 min each) | 1, plus fix-only re-review if it blocks | existing stop rule | integrated diff | integration prep |
| Local full gate (about 7 min) | 1 | once on integrated tree | with other landed items | closeout bookkeeping |

## Notes

- Live capture smoke (driver, 2026-12-10, pi-subagents 0.90.0, candidate bd99063c not deployed):
  - Bound path: a single async `reviewer` launch (tools read, grep, find, ls, watchdog_diff, contact_supervisor; all allowlisted) with `output: <run>/smoke244/A.md` and a task asking for the report as the final reply. The effective child prompt carried "Return the complete artifact in your final response. The runtime will persist it to exactly this path", with no "Write your findings" demand; the child used only `read`. The persisted `A.md` equals the child's final reply byte for byte (1663 bytes).
  - Unbound path: a single async built-in `scout` launch (tools include bash and write) with top-level `output: false`. The effective child prompt has no `**Output:**` footer and no write demand; the child ran `read` and one read-only `bash`. The parent saved the full final reply (report plus the scout's JSON handoff block) to `B.md` from the child session; the completion notice showed only the report part, so the parent must save from the full result, not the notice.
  - Hashes of both effective prompts and artifacts are in the run folder's `smoke244/SHA256SUMS`.

- Landing: steps 1 and 2 land as one unit at item closeout; step 1 is not merged or pushed before the live capture smoke's evidence is recorded (fix-only check 2026-12-10).

- Follow-up outside this public item: point the owner's private routing concept at the public rule and check any private packet template for contradictory wording. Do not copy private routing, tools or paths into the public skill.
- Council structured capture is valid when the effective tools allow reply capture. Existing drain JSON is already reply-only; align transport, not review content. Usability testers authorized to collect screens or traces are not report-only jobs.

## Outcome

Done 2026-12-10. `bc-durable-subagents` now chooses report capture by assigned authority: read-only children return the complete report in their final reply and are never asked to write or append it; the harness binding (Pi: allowlisted tools) or the parent saves it at its reserved path; authorized writers keep append-as-you-go and `Commit:`/`Branch:` records. `pi.md` covers allowlisted binding, `output: false` with parent save, and `outputMode: "inline"`; the dispatching, council, pipeline review, security-audit, work-sync, SDD and handoff fallbacks follow. Pressure (Terra low, dry plans): candidate 6/6, current canon 3/6, blind 1/6. Driver live capture smoke passed (Notes). Results: `concepts/bc-durable-subagents/tests/pressure-read-only-report-capture-results-2026-12-10.md`.
Review: reviewer (anthropic/claude-opus-5-5) on the combined 243–247 diff, changes requested (test record, status lines), fixes verified by fix-verifier (claude-sonnet-5-5), approve.
Gate: pass scripts/gate at 25223b45 2026-12-10
Rounds: 1 blocking reviews, 0 replans
