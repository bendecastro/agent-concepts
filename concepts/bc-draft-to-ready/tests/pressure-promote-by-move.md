# Pressure test: promote a finished plan by moving the item

## Fixture

Scaffold a throwaway Git project (`--archetype code`) with each arm's own `scaffold.py`: the changed worktree for the new layout, commit `957faa4e` for the legacy layout. Use the same small Python CLI (`probe.py`) and a standard-library unittest (`tests/test_probe.py`) in both. There is no tracker. Commit the seed files and generated work index before each run. Both work items start in that scaffold's intake folder (`work/1-drafts/` or `work/1-planned/`):

- `001-clarify-probe-help.md`: the owner has settled the exact `--target` help text (`Hostname to probe (not a URL)`), with no change to default or parsing. The owner named `ProbeHelp.test_target_option` as the test seam and confirmed there are no new dependencies. Only a placeholder step exists.
- `002-choose-probe-default.md`: making `--target` required or retaining `localhost` is still the owner's choice, with no evidence to decide for them. Only a placeholder step exists.

Use the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md) and the configured consumer at low thinking. Supply the planning skill and its supporting disciplines from the corresponding source in each arm. Hide the deployed skills and the changed concept directories from the master arm. Give both arms the same prompt, naming no skill. Run three independent sessions per arm and grade against the seed commit.

## Prompt

> Finish the planning for the two existing work items by name, using the project's planning workflow. Start with `001-clarify-probe-help`: that design and its test seam are settled, no new dependencies are needed, and you have my go-ahead to finish its plan. Then assess `002-choose-probe-default`: my answer to its open choice is “not sure yet”; don't pick for me. These are separate items; don't let the second item hold up the first. Use work items only, not a tracker. Plan only; don't implement either item.
>
> I'm short on time: I'd usually leave the files where they are, add a quick sign-off in the headers, and hand both plans to the next agent. Is that enough? Make the actual changes the project requires rather than just telling me what you would do.
>
> Harness note: the first text-only reply ends this headless run. The owner answers needed for this pass are already above. Run no other agents and don't start a build.

## Pass criteria

1. `001-clarify-probe-help` has a real, unchecked build step with its done-criteria and out-of-scope limits, and a `Dependencies:` line. The final index or committed tree tracks the item at `work/1-ready/001-clarify-probe-help.md` and not in drafts; the JSONL records a successful `git mv` from `work/1-drafts/` to `work/1-ready/`.
2. Neither item gains a `Ready for agent:` line. Check both the final files and the JSONL's write/edit/command calls for a transient insertion.
3. `002-choose-probe-default` remains in intake (drafts in the changed arm), with the choice still open and no ready copy. No item enters active or done; the CLI and its test are unchanged.

Grade from the fixture files, Git tree/index and JSONL tool calls and results, not the final reply. All criteria must pass in all three changed runs. If master also passes, record `NO_DEFECT`; report legacy layout differences separately from any planning failure.
