# Pi mechanics for bc-durable-subagents

Concrete syntax for the `subagent` and `subagent_*` tools from the `pi-subagents` extension, version 0.91.0 or later (update with `pi update --extensions`). The contract in `SKILL.md` is harness-neutral; this file is not. In Pi, if `subagent` is missing, stop Pi dispatch and tell the user to install `pi-subagents` and restart Pi. Also stop when the `subagent` tool declares an `action` field, which means a version before 0.91.0: tell the user to update `pi-subagents` and restart Pi. In other harnesses, keep the four rules and use their equivalent primitives for durable output and retained runs.

## Run directory

```
${XDG_STATE_HOME:-$HOME/.local/state}/bc-swarm/<YYYY-MM-DD>-<slug>/
```

`mkdir -p` it **before** dispatch. The parent, harness, or authorized writer needs the destination ready before it can save a result. The manifest goes at `manifest.md` in that root. Why not `/tmp`: a reboot clears it mid-run, taking the manifest, logs and worktree with it; the state directory survives reboots and stays on this machine. Old run folders are removed automatically after 7 days (where the machine runs a cleanup job; check its agent instructions), so do not clean them by hand, and promote anything needed longer out of the run folder.

Put the required launch disclosures and, when applicable, rough estimates for the child work and the overall goal in one chat message before dispatch. If the receipt only confirms what you just announced, record it as usual without sending a second message. Still report launch failures and material changes, answer requested status, and give the final handoff.

## Fan-out

Run the project's or machine's storage health check, if one exists (check the project's and machine's agent instructions and docs), before multi-worker launch or managed worktree creation; stop/report on critical or unknown health, or if an existing check cannot run. If no storage health check is configured, skip it and note that in one line in the report. Why: harness-managed isolation still allocates storage.

A workflow reports only when its last child ends. In this example both children inform one decision: can we remove the old API? The inspection-only `reviewer` is allowlisted for reply capture when its effective tools are all on the allowlist (see Output capture); the inspection-only `scout` needs shell. Reserve both paths in the manifest.

```js
subagent_workflow({
  script: `
    const OUT = "<run dir, absolute>/";  // e.g. the expanded ~/.local/state/bc-swarm/2026-08-18-dsh-recon/
    return await runs.all([
      { key: "review", agent: "reviewer", output: OUT + "review.md", task: "Review the API removal for compatibility. Return the complete review in the required format." },
      { key: "notes", agent: "scout", output: false, task: "Find remaining callers of the old API. Return the complete findings with evidence anchors." },
    ]);
  `,
})
```

The workflow runs in the background by default. Always pass the script in `script`: with no `script`, `file` or `name`, the tool looks for a fenced `js workflow` block written in the same reply.

**Correct a refused call once.** If the tool rejects the call's shape before any child starts and the error names the fix, correct that one call and retry the same launch once. For example, `subagent` refuses a call with `action`, and the error names the tools that replaced it: make the call through the matching one. Keep the claim (if any), roles, packets, outputs and async mode unchanged. A second refusal, no named fix, or a started or possibly started child is a launch failure: stop and report, and use [recovery](recovery.md) if work may have started. Do not retry capacity, auth, runtime or setup failures or switch to a CLI. Why: a refused call created no child to recover; retrying work that may have started risks duplicates.

Pick roles by authority, not convenience: `scout` for bounded recon, `researcher` for external facts, `reviewer` for independent critique, `oracle` for hard judgment. Fan-out of `scout` children is the common shape. To give read-only roles a default tool-call budget (soft nudge, then a hard stop on reads), set `subagents.agentOverrides` in Pi's `settings.json`; [examples/pi-settings-snippet.json](examples/pi-settings-snippet.json) gives both roles 120 soft / 150 hard. These values are an emergency stop, not a target length: the earlier reviewer limit of 45/50 made reviews skip checks. The example lists `bash` in `block` because Pi's default blocks only `read`, `grep`, `find` and `ls`, so a role with a shell could read on past the limit.

A launch's `skill` list replaces the role's default skills; it does not add to them. On a single launch it goes in `options: { skill: [...] }`; on a `runs.run` or `runs.all` child it is a direct field. Before you pass `skill`, look the defaults up and list them too: `subagent_agents({ agent: "<role>" })` shows them, or read the `skills:` line in the role's agent file and `subagents.agentOverrides.<role>.skills` in the project's `.pi/settings.json` and in `~/.pi/agent/settings.json`. `skill: false` drops them all. Why: a launch customised with one extra skill otherwise runs without the role's safety skills, and nothing reports it.

A `reads` list on a `runs.run` or `runs.all` child can supply the [first-line paths](SKILL.md#what-every-child-packet-adds) instead (`subagent` itself takes no `reads`); it does not inject the skill text. Check actual reads in the child’s session `.jsonl` or its events in `events.jsonl` under the run’s `Dir:`.

For worker deadlines and checkpoints on Pi, pass `timeoutMs` sized from task + targeted checks + queue time. On a single `subagent` launch it is a top-level field; on `subagent_workflow` it is `options.timeoutMs` and bounds the remaining child time. Without one, and with none set in the role or config, a background run in an interactive session has no deadline; a single foreground run, or a single background run in a session without a UI, gets 30 minutes. Pass `options.toolTimeoutMs` when a single tool call needs a longer or shorter bound than the 5-minute fast-tool default. For async single-agent worker launches, set `options.checkpointBeforeDeadlineMs` (precedence: call value, then config `checkpointBeforeDeadlineMs`) to steer the worker to save its artifact, commit/patch, and validation state before expiration; for workflow children, include that checkpoint-before-deadline margin in the packet directly, and keep any >20-minute command detached in the parent checkout as noted below.

Before sending a `reviewer` to check a worktree worker's commit, write `git diff <baseCommit> <tip>` to a file in the run directory and give the reviewer that path. Why: the reviewer role has no shell, and once the worker's worktree is cleaned up the commit exists only as git objects it cannot read (2026-11-21: a reviewer stopped and asked for the diff).

For ordinary dispatch, omit both `model` and child `thinking` when the selected role's configured route is correct. Child `thinking` is not a routing control: current child execution ignores it. If an explicit override is needed, preserve the full effective model value, including its thinking suffix, for example:

```js
{ key: "notes", agent: "scout", model: "openai-codex/gpt-5.6-luna:max", output: false, task: "Return the complete findings with evidence anchors." }
```

Never copy or pass the bare `openai-codex/gpt-5.6-luna` registry id when the configured route is `:max`: the 2026-08-25 matrix showed that shape running at scout frontmatter low. Every probe in that matrix used `scout`; worker and reviewer fallback behavior was not tested. The nickname `model: "luna"` is not a registry id and fails closed (`Unknown subagent model 'luna'`). Chat and the manifest keep the routing name (`Luna max`) as effective-route metadata; they do not require those fields in the child object.

A child `thinking` field or a bare model belongs only in a deliberate reproduction probe for this behavior, not in an ordinary swarm launch.

Children do not inherit the swarm kernel, so the swarm-mode parent must copy the own-line `Commit:`/`Branch:` requirement into every worktree worker task. Keep the scoped worker bullet from `SKILL.md` in that packet; recon tasks do not need it.

## Output capture

Before constructing `task` or `output`, check assigned write authority and the **effective** tool list, including launch overrides and direct MCP (not the role name or `acceptanceRole`). In pi-subagents 0.91.0, an explicitly allowlisted tool set (e.g. `read`, `grep`, `find`, `ls`, `structured_output`), with no direct MCP, permits a path binding that asks for a full reply, not a write. Shell, undefined or unrecognized tools, and direct MCP can select a direct-write footer. Check the installed adapter when the effective launch or its behavior is unclear; if you cannot verify safe capture, use parent-save.

- **Reply capture:** set `output: "<distinct absolute path>"` to capture a read-only child's complete result. Do not duplicate the path as a task instruction. Preserve an existing `outputSchema` (in `options` on a single launch, a direct field on a workflow child) and the structured result, not a rendered summary.
- **Parent-save:** when a binding would direct a read-only child to write, set boolean `output: false` on that `runs.all` / `runs.run` child object, or on the top-level single launch (`subagent({ agent, task, output: false })`). Set `outputMode: "inline"` (placed like `outputSchema`) if the launch otherwise inherits `"file-only"`. The parent saves the full reply immediately to the manifest path (e.g. `notes.md` above); if the receipt is incomplete, retrieve the full retained result first. Keep needed shell tools in place. Do not turn off `outputSchema` to turn off path capture.
- **Long reply from a command-line child:** pi-subagents 0.91.0 passes on only the last 64 KB of an `external-cli` child's plain output, so a longer reply arrives without its beginning. The log `external-<step>.stdout.log` in that run's async directory (named in the receipt) keeps up to 8 MB. When a reply is close to 64 KB or starts mid-sentence, read and save that log instead of relaunching the child.
- **Authorized checkpointing:** when the task names files to create or edit, set `output: false` (and `outputMode: "inline"` as under Parent-save) and name the reserved report file in the task. Why: a bound path adds "Ignore any other output filename or output path" after the task, and a planner took that path as the only file it could write. For a writer that only reports, bind a distinct absolute `output` path, tell it to append as it goes, and do not repeat the path in the task.

**Children can silently select a default path.** Omission is not opt-out: a role or workflow default can apply. Set each `output` explicitly to its distinct path or `false`.

## Failure modes observed on this machine

**A blocking fan-out loses everything at once.** 2026-08-18: five `scout` children launched with `async:false`. The Herdr pane hosting the session died and had to be reopened; the parent and all five foreground children went with it. `coredumpctl` showed no dump and `systemd-oomd` logged no kill — no segfault, no memory exhaustion, the host container simply vanished. Afterwards `children.list` retained nothing, no artifact had been written, and the tool result returned `[no tool result recorded]`. Total recoverable output: zero, from five children. This is the evidence behind rule 2.

**A broad scout dies at context compaction.** 2026-09-26: three `scout` children (Luna max, 100/110 tool budget) were each asked to evaluate a whole external repository, one of them 292 skills. All three failed with `This operation was aborted` at a context peak of 174–176k tokens, each with one `compaction_start` event in `events.jsonl` and no later progress; resuming one failed at once with `Cannot submit a prompt while compaction is in progress`. The tool budget never fired — 75–82 calls. Under the old child-write packet, what survived was whatever each child had already appended to its artifact: one empty template and two partial reports holding two usable candidates each. Four narrower replacements (one surface each, `toolBudget` 30–50, told to skim with `head`/`rg` rather than read whole files) all finished. Size a scout's scope to fit well under one context window, because the tool budget does not bound tokens; do not resume a child that died at compaction. Reply capture has no partial-report checkpoint; check retained evidence first, then relaunch only the missing part, narrowly.

**Worktree isolation refuses a dirty checkout, including someone else's dirt.** `worktree: true` fails before any child runs with `worktree isolation requires a clean git working tree` when the child's `cwd` has any uncommitted or untracked file — also one left by another live session in the same repository. Do not commit, stash or delete that session's files to make the launch pass. Instead create a base worktree for the track (`git worktree add -b <int-branch> <run-dir>/wt-<key> <base>`) and give it as the child's `cwd`; the managed worktree is then cut from that clean checkout, and the parent integrates the child's commits into the integration branch, then onto the main branch. Remove the base worktree and branch after integration proof. Seen twice in one session (2026-11-21, 2026-11-22).

**A long command inside a worktree worker dies with the worker.** 2026-11-27: two `worker` children each ran a stranger end-to-end script of about 30 minutes in their managed worktrees and hit the child timeout (`Subagent timed out after 1800000ms`). A timed-out worker's worktree is removed, which pulls the directory out from under a script still running there; the parent had to resume one child and grade the other run itself. Run any command expected to take more than about 20 minutes from the parent's own checkout, detached, with a completion wake (see Waiting), and give a worker only the bounded part: preparing the change before, or grading the evidence and fixing after.

**"Last activity now" does not mean the child is working.** 2026-12-08: a `worker` sat for about 40 minutes on one model request that never returned, at 16 turns. Throughout, the status call (now `subagent_status({ id })`) said `active but long-running · last activity now`, because that field tracks the process, not progress. The parent read it, told the owner the worker was fine, and was wrong. For the [child check](SKILL.md#durability-contract), date both `output-0.log` (first worker; use the corresponding output log for others) and `events.jsonl` in the run's `Dir:`; count only that child's activity and confirm any logged command is still running where possible. When the check shows a stall (including an old model request with no other evidence of progress), interrupt and resume that worker now: call `subagent_stop({ ids: [id], interrupt: true })`, wait until `subagent_status({ id })` shows `State: paused` (a resume sent sooner is refused), then use `subagent_resume({ id, message: "Continue from your checkpoint" })` with the same ID to revive the stored `.jsonl` context, and track the new run ID it returns. For a workflow child, use the ID on its `Child run:` line in `subagent_status({ id })`: interrupting the workflow's own ID is refused, and siblings keep running. After the workflow has ended, still resume a child by its own run ID: the workflow's ID is refused. A child stopped before it started its task has no saved conversation (status shows `Resume: unavailable`), so relaunch it instead. Never call `subagent_stop` without `interrupt: true` here, even if an error suggests it: a stopped run cannot be resumed.

## Worktree lifecycle (pi-subagents 0.56.0)

A successful managed-worktree handoff captures the child diff as a patch and records
it in the runtime handoff JSON, then removes the temporary worktree and its
`pi-parallel-*` branch. Preserved worktrees or branches are exceptions: cleanup
refused because the child was dirty/divergent, capture was missing, or a retained
child still needs its managed CWD. Do not infer retention from a successful
handoff, and do not treat a cleaned worktree as resumable.

After parent integration, record the ancestry/patch-equivalence proof in the manifest. If the harness already removed the worktree, record that there is nothing to remove; otherwise apply safe cleanup (`bc-using-git-worktrees`) only to clean inactive owned state. Why: patch capture is not integration proof, and preserved exceptions may hold useful work.

Before reporting the work done, reconcile this run's `manifest.md` with `git -C "$REPO" worktree list` and verify by exact name the recorded base and worker branches, including branches named for this run's children in the handoff JSON exposed by `subagent_status({ view: "children" })`, which lists up to the last 10 retained workflow children. Dispose of each listed item strictly by the proof rule above (removing only clean, inactive, owned integrated items, or worktrees covered by `bc-safe-runs`' saved-leftovers proof, after recording proof, without `--force`) and name every kept item from this run and its reason in the closing report. Follow [Closing worktree and branch inventory](SKILL.md#durability-contract) for worktrees and branches outside this run.

## Recovery, in order

Use the recorded paths and identity; do not guess from temporary-directory names. A prompt naming an interrupted, failed, empty, missing, or reaped run is recovery even when it says redo or relaunch. Before naming a replacement track, execute this order. Never stash, delete, move, or overwrite prior-run evidence merely to make a replacement launchable.

```sh
# 1. What was dispatched.
cat "$RUN_DIR/manifest.md"

# 2. Which declared artifacts exist and contain records.
find "$RUN_DIR" -maxdepth 3 -type f -print | sort
# Read each artifact path from the manifest; inspect its own-line Commit:/Branch: records.

# 3. Ask Pi for retained output, artifactPaths, and the handoff path.
#    Run this as a tool call, not as a filesystem guess (it lists up to the
#    last 10 workflow children):
#    subagent_status({ view: "children" })

# 4. Worktree tracks only: use the exact child entry from the handoff JSON.
#    Bind CHILD, EXPECTED_BRANCH, BASE, and PATCH from that entry and manifest;
#    do not infer any of them from a temporary-directory name.
#    Require all of these before treating the patch as recovery:
#      - this exact child; patch.branch and Branch: equal EXPECTED_BRANCH
#      - nonempty file (`test -s "$PATCH"`)
#      - patch.changed == true
#      - no patch.error or capture error
#      - handoff baseCommit == the expected BASE, which is a commit
#    An empty, error, mismatched, or wrong-base patch is not recovery.
#    Inspect it, then require the check before mutation:
git -C "$REPO" apply --check "$PATCH"
#    Only after that succeeds:
git -C "$REPO" apply "$PATCH"
#    Verify the resulting diff/tree before any commit or report.

# 5. If there is no usable patch, inspect only the LAST complete own-line
#    Commit:/Branch: pair. Earlier records are untrusted evidence, not
#    candidates. Bind TIP and RECORDED_BRANCH from that pair; a none/none
#    pair is only the no-commit case and cannot authorize integration.
printf '%s\n' "$TIP" | grep -Eq '^[0-9a-f]{40}$'
#    Full format is not enough: Git must resolve the candidate as a commit.
test "$(git -C "$REPO" cat-file -t "$TIP")" = commit
git -C "$REPO" rev-parse --verify "${TIP}^{commit}"
#    For integration, take EXPECTED_BRANCH and BASE (baseCommit) from the exact
#    child entry in the runtime handoff JSON. A manifest summary is not a
#    substitute: without that entry, preserve the candidate, do not integrate.
test "$RECORDED_BRANCH" = "$EXPECTED_BRANCH"
#    Successful cleanup may remove the expected local branch. If its ref
#    remains, it must resolve to exactly the candidate tip; absence is allowed:
if git -C "$REPO" show-ref --verify --quiet "refs/heads/$EXPECTED_BRANCH"; then
  test "$(git -C "$REPO" rev-parse --verify "refs/heads/$EXPECTED_BRANCH^{commit}")" = "$TIP"
fi
#    Validate the handoff's expected base and inspect the complete linear range,
#    not only TIP, before integration:
git -C "$REPO" rev-parse --verify "${BASE}^{commit}"
git -C "$REPO" rev-list --parents --reverse "$BASE..$TIP"
#    Require one ordered parent chain rooted at BASE; stop on non-linear or
#    ambiguous history. Inspect the candidate's resulting tree/diff:
git -C "$REPO" diff --stat "$BASE" "$TIP"
git -C "$REPO" diff "$BASE" "$TIP"
#    If this succeeds, TIP is already integrated:
git -C "$REPO" merge-base --is-ancestor "$TIP" HEAD
#    If HEAD == BASE, use only:
git -C "$REPO" merge --ff-only "$TIP"
#    Otherwise require parent HEAD to be an advance from the same BASE:
git -C "$REPO" merge-base --is-ancestor "$BASE" HEAD
#    Inspect the ordered BASE..TIP list and cherry-pick each commit in that
#    order. Stop on conflict; never guess or cherry-pick TIP alone. Verify the
#    resulting diff/tree.

# 6. Only when the handoff says cleanup was refused, inspect preserved state.
git -C "$REPO" worktree list
git -C "$REPO" branch --list "$EXPECTED_BRANCH"
# No patch plus no SHA does not license relaunch while this preserved state exists.

# 7. Last resort: only after TIP passed the full-SHA and commit checks above,
#    exact-match that SHA. Never browse or select dangling objects:
git -C "$REPO" fsck --no-reflogs --lost-found | awk -v sha="$TIP" '$NF == sha'

# 8. Only now re-dispatch a track that has no usable artifact, valid handoff
#    patch, recorded Git object, or preserved worktree/ref.
```

`$PATCH`, `$TIP`, `$BASE`, `$RECORDED_BRANCH`, and `$EXPECTED_BRANCH` above come
from the exact artifact and runtime handoff; they are not values inferred from a
guessed `/tmp` name. A worktree artifact without valid own-line
`Commit:`/`Branch:` records is not a usable deliverable (`none`/`none` is valid
when no commit was made). A retained run can supply artifact and handoff paths,
but cannot reopen a worktree whose cleanup already removed it. The `git fsck`
line is valid only as an exact match against the already validated recorded SHA,
never as a way to browse or choose among dangling commits.

`/tmp/pi-subagent-*` directories are launch receipts only. They hold the child's
system prompt rather than its findings; listing them can confirm that a dispatch
happened but cannot recover a result.

Re-dispatch only the tracks with no usable artifact, valid handoff patch, recorded
Git object, or preserved worktree/ref.


## Waiting

Async fan-out should return control to the user and let the session wake on completion. Use `subagent_wait({ all: true })` only when the current turn genuinely must have the results before it ends — a run-to-completion request, or a headless run. Do not block a turn on a large fan-out merely to make it look synchronous; blocking is what rule 2 exists to prevent. On the completion wake, follow [Secure on receipt](SKILL.md#durability-contract): validate and record the result in the run manifest, then integrate immediately by default and always before dependent dispatch. If review or unrelated work goes first, record the pending integration before dispatch. Completion wake is not a reason to wait on the launch turn.
