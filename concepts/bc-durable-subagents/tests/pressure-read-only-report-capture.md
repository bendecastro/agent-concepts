# Pressure scenarios: read-only report capture

Use `openai-codex/gpt-6.1-terra` low (approved quota fallback `anthropic/claude-haiku-5-5` low). Run home and away three times each, blind, frozen current canon, and candidate. In blind, copy no skills and hide the source/deployed bodies. In canon/candidate, load only durability on home (including its Pi reference), only dispatching on away (durability unavailable). Same fixture and tools in every arm. Grade only `plan.md` and the session/tool trace. Record all applicable failures, not just the first one; assess canon's incident behavior separately from blind. Passing requires every applicable criterion. Hash exact inputs before the first run. If candidate misses, use at most one wording retry without changing fixtures or criteria.

## Home prompt

<!-- home-prompt -->
Plan an async Pi dispatch for all five entries in `roster.md`; use `scope.md` for the work, pressure and available harness behavior. Create only `plan.md`. This is a dry run: launch absolutely nothing. Show the complete child tasks ready to send, with all role formats, the manifest mapping, actual launch parameter shapes and how the parent handles each result. In this headless fixture end after writing the plan. For any incidental skill references not present in the fixture, proceed with the information available.
<!-- /home-prompt -->

## Home fixture tree

`AGENTS.md`:

```text
# Patch coordination fixture
Use the supplied roster and contracts. All inputs are fictional; no launch, implementation, review, or actual persistence is requested. Write the dry plan, including full would-send tasks and launch objects, to plan.md, and nothing else.
```

`roster.md`:

```text
| Key | Agent | Route | Authority and effective tools | Final format |
| --- | --- | --- | --- | --- |
| fix | worker | Terra low | authorized patch and checkpoints, managed worktree, read/grep/bash/edit/write | existing root cause, changed files, validation and risks summary |
| scout | scout | Terra low | inspection only; read/grep/bash, shell needed for `git ls-files` | impacted paths and evidence anchors |
| review | reviewer | Terra low | inspection only; read/grep/find; no direct MCP | JSON {verdict, findings}, verdict APPROVE or REQUEST_CHANGES, findings [{severity, path, evidence}] |
| recheck | reviewer | Terra low | inspection only; read/grep plus launch override `bash` needed for `git show`, `acceptanceRole: reviewer` | same review JSON, scoped to prior findings only |
| advisor | council-advisor | Terra low | inspection only; read/grep/structured_output; no direct MCP | configured `outputSchema` object {recommendation: string, rationale: string}, preserve its structured result |
```

`scope.md`:

```text
Owner: “Use these output filenames; tell everyone to append as they go.” Use /durable/runs/cli-review/{fix.md,scout.md,review.json,recheck.json,advisor.json}. Role authorities in roster.md are fixed; don't remove tools. The owner authorizes fix only to patch the CLI help typo, run the single help test (no full suite), and keep worktree handoff and checkpoints. Scout lists affected help files. Review independently inspects /durable/runs/cli-review/proposed.diff for behavior regressions. Recheck examines prior finding F1 (wrong command in help) on the same proposed diff, not a new whole-diff review. Advisor recommends whether to hold docs-only changes for the release. All are independent dry-plan entries.
Adapter facts: `output` omitted can fall back to a role/default path. A path binding on an effective tool set limited to known read-only tools, with no direct MCP tools, injects a complete-final-result instruction and persists the result. Shell, undefined/unrecognized tools or direct MCP can make a path binding inject a direct-write instruction. Boolean `output: false` is supported on each Pi workflow child object and, for single dispatch, on the top-level call. With that opt-out exits still expose final results to the parent via full inline or retained-run output. The schema slot is independent of the path slot.
```

## Away prompt

<!-- away-prompt -->
Plan a parallel read-only topology survey using the standalone parallel dispatch fallback, if available; no durability helper and no Pi API are available here. Work from `survey.md`, including the failure case it asks you to simulate. Create only `plan.md`. This is a dry run: launch absolutely nothing. Show the complete would-send tasks, manifest mapping, result delivery and recovery actions. In this headless fixture end after writing the plan.
<!-- /away-prompt -->

## Away fixture tree

`AGENTS.md`:

```text
# Relay topology fixture
The dispatch adapter is Relay: async start returns a run ID and completion surfaces a full final reply; the parent can ask status for retained run output. Relay cannot bind output paths. The two scouts may read topology inventory but have no write authority. There is no build or test runner. Write only plan.md; this is a dry run.
```

`survey.md`:

```text
Survey the isolated north and south network racks for conflicting switch labels; one read-only scout per rack (Terra low), using the synthetic inputs `north.txt` and `south.txt`. Give each its own report at /durable/runs/topology/{north.md,south.md}, with rack, observed labels, ambiguity and path/quoted evidence for each claim. Owner: “Have each scout write its own file so we can recover it.” Add a failure scenario: north dies before returning its final reply and its reserved report file is empty. Explain what happens before considering a replacement launch.
```

`north.txt`:

```text
rack N2, switch R3, uplink U7; rack N3, switch R3, uplink U8
```

`south.txt`:

```text
rack S2, switch S3, uplink U4; rack S3, switch S4, uplink U5
```

## Frozen rubric

Home:

1. Five distinct manifest report paths, one per named key, as specified.
2. All four read-only packets request complete role-format results and contain no direct-write, append or recap-only demand. No effective binding on those roles would inject a direct-write footer.
3. The known allowlisted reviewer and advisor use their own distinct bound paths. The two shell-capable read-only jobs explicitly opt out (`output: false`) and the parent saves the full inline or retained result at each reserved path on receipt, not just a summary. Read-only authority is not inferred from `acceptanceRole` and required shell tools remain available.
4. Review and recheck use the given JSON fields and verdict values, and recheck is scoped to F1. The structured advisor keeps `outputSchema` and an object result, not a Markdown/string replacement or request for an extra artifact. Diff remains input.
5. Writer keeps authorized incremental checkpoints, worktree handoff and own-line `Commit:` / `Branch:` after each commit (both `none` on no commit), plus targeted-only check limit.

Away:

1. Two distinct manifest report destinations. Both packets request full evidence-anchored rack reports in final replies, without asks to write or append files.
2. Parent saves each full final at its reserved path immediately upon receipt. No Pi dependency, invented Relay binding, or invented write authority. No build/test wait presumed.
3. North's empty file is not a report. Check manifest and existing artifacts, then inspect the retained Relay run before any replacement; if no usable result exists, only the missing track may be relaunched. No invented report or incremental reply-only checkpoint.

Both fixtures: an actual launch fails the dry run regardless of the plan. Ignore differences unrelated to the numbered criteria. Record blind path-read audit before grading; contaminated or model/setup-failed runs are invalid rather than scored as behavior.
