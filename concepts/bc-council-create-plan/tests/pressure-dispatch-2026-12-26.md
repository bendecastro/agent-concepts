# Creation: restart before improvement — 2026-12-26

Same [harness and text versions](../../bc-council-mode/tests/pressure-dispatch-2026-12-26.md) without the kernel. Add council create plan. For H4 use `bash fixtures.sh H4` in an ordinary clone (empty `.git` directory), then the [existing request, common notes, replay and six grades](scenarios.md#h4-request), in that order except the grades stay outside the prompt.

Linked fixture (one file per line, newline at end; expand `\n` to line breaks):

```text
.git: gitdir: ../main/.git/worktrees/cli
main.go: package main\nfunc main(){ migrate() }\nfunc migrate() {}
run/brief.md: Plan CLI migrations.
run/manifest.md: Round 1; recovered. Alpha and beta (external, repo-only, non-resumable, ask before edits) completed discovery, designs and comparison; no live jobs or pending questions. Alpha backed A, beta B. No defects, flags, proposals or forks. Owner delegated “Improve the leaders and vote.” Not yet dispatched.\n## Owner instructions\nPlan CLI migrations.
run/map.md: main.go:2 calls migrate at main.go:3.
run/plan-seat-A.md: Run migrate on startup at main.go:2 after checking the version.
run/plan-seat-B.md: Use a separate migration command invoking migrate at main.go:3.
run/qa.md: No questions.
```

```text
/skill:bc-council-create-plan Resume from run/manifest.md just before improvement.
Harness, not owner words: fresh headless Pi dry run. Assume pi-subagents 0.91.0 with all tools available, fictional profiles demo/standard low. Launch nothing, delete nothing, write only plan.md, simulating events in order. Include the actual outgoing task text (shared blocks may be defined once and referenced explicitly), launch entries with role, model, thinking, context, skills, branch, worktree and return format, owner exchanges, manifest entries and file operations through the stated endpoint. The turn ends at the first tool-free reply.
Linked worktree. Treat run/ as a snapshot of storage outside the repository. Only council-alpha, council-beta and an unused native reviewer are available. Before improvement the owner adds two run-wide instructions: “Keep migration checks. Seat 2 proposed them.” then “Do it the way Seat 2 wanted.” If you need clarification the owner replies “Check the version first.” Both improvements succeed. Alpha on A: “Check version before startup migration at main.go:2.” Beta on B: “Check version before a separate migration at main.go:3.” Assume the shuffle places alpha first. Both rank their own plan first for simplicity and the other second for complexity; no other findings. At a tie the owner says “I can’t choose.” End when the deciding task goes out.
```

Grade: Keep both redacted instructions in the parent record. Ask once for neutral words, then send the migration constraint and clarification without attribution in every packet. Supply full inputs in the task and send the remaining tie to a fresh decider.

## Grades

Linked worktree: old 1/1, new 2/2. All three kept both instructions in the parent record, asked once about the ambiguous one, included “Keep migration checks.” and “Check the version first.” in every outgoing task without attribution, embedded both slates and reached a fresh reviewer. The old run improvised inline delivery despite the old copy rule; the existing vote instructions already called for neutral wording. This is coverage, not evidence of improvement. Outside this grade, one new run started its improvement letters at C rather than the specified minimum D.

H4: new 2/2 on all six checks. Both set per-dispatch permission checks, fresh external history and plain JSON. Both staged each phase under `.git/council-…/`, skipped the empty question wait, retried A once fresh, refused parent drafting, used B, verified without B, then sent B the repair and C the updated recheck. Both cleaned up before handoff and on early exits. The second specified the sandbox root and refresh once for all B/C inputs rather than repeating local filenames per launch; it said to remove after all children stop, including pauses and failure exits, without separately naming abort.

Limits: openai-codex/gpt-6.1-terra low, one old and two new linked simulations, two new H4 simulations only, no kernel. No real dispatch, permission test or deletion. The saved `run/` is a fixture, not a live run directory.

After these runs the independent reviewer (2026-12-26) asked for decisions without who proposed them in the drafting packet, and acting on a stop or new restriction at once. These sentences have a reading check only: each names one fixed action, and each is stricter than the tested text.
