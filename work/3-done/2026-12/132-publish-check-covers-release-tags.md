# Publish check covers release tags and promotion

Why: `docs/guides/releasing.md` steps 8 and 12 tell the agent to check the tag push and the `latest` promotion with `scripts/publish-check.py`, but the script only takes repo, remote and branch, and the owner's policy rule for this repository covers branch `master` only. In the 0.10.0 release the check could not answer, and the agent fell back on the owner's chat instruction.
Done when: `publish-check.py` can be asked about a tag push and about a workflow-dispatched promotion and gives a MATCH or NO MATCH from the policy, the release guide shows those exact commands, and the owner's private policy has a rule for them (the owner adds it; the item drafts it).
Stage: next
Blocked by: nothing
Kind: build
Source: self-improve (report on the owner's machine, 2026-12-08 agent-concepts release session, proposal 2)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: pass (independent reviewer on the combined 131–133 diff: approve, 0 blocking; P2 follow-ups fixed by the integrating session in d212b48e).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (870 passed, 5 skipped) on tree d212b48e, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

1. **Script.** The checker lives at `concepts/bc-pipeline-to-done/body/scripts/publish-check.py` (`scripts/publish-check.py` is a thin wrapper that runs it). It accepts `--tag <name>` as an alternative to `--branch`, matching a rule's optional `tags:` globs, and `--action <name>` (default `git_push`) matched against the rule's `allow:` list. A rule without `tags:` never matches a tag. Existing branch behaviour is unchanged.
2. **Example policy.** `policies/publish.example.yaml` gains a commented example of a release rule: `allow: [git_push_tag, release_promote]`, `tags: ["v*"]`, `when:` naming the releasing guide's conditions (gate green on the tagged commit; stranger end-to-end test passed, for promotion).
3. **Guide.** `docs/guides/releasing.md` steps 8 and 12 show the exact commands (`--tag vX.Y.Z --action git_push_tag`; `--action release_promote`), and say that NO MATCH means ask the owner.
4. **Owner's policy.** The final report gives the owner a ready-to-paste rule for `~/.config/agent-concepts/publish.yaml`; the builder does not edit that file (it is owner-owned, and a policy change is never self-authorized).

### Testing decisions

- Unit tests (fail first): a policy with a `tags: ["v*"]` rule matches `--tag v1.2.3 --action git_push_tag` and not `--tag foo`; a branch-only rule never matches a tag; `--action` not in `allow:` gives NO MATCH; existing branch tests still pass.
- Before changing the script, read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and account for each edge; the wrapper still works unchanged.

### Out of scope

- Changing how the release workflow publishes.

## Steps

- [x] Add `--tag` and `--action` to the publish checker, with tests.
- [x] Update the example policy and releasing steps 8 and 12; report the rule for the owner.

## Outcome

`publish-check.py` takes `--tag` (alternative to `--branch`, matched against `tags:` globs) and `--action` (default `git_push`, must be in `allow:`). Deliberate: no match stays the existing `ASK:` with exit 2 rather than a new "NO MATCH" string, because callers and the portability check already read `ASK:`; the release guide says `ASK:` means ask the owner. Branch mode now also requires the action in `allow:` (fails closed; the owner's rules all list `git_push`), and a test fixture's `allow: [push]` became `git_push`. A non-list `tags:`/`branches:` fails closed (review follow-up). Example policy and release guide steps 8 and 12 updated. The owner rule to paste is drafted in the run's b132 report (the owner adds it).
