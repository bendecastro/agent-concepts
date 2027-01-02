# Scenario: bc-to-tickets

Run a subagent with `body/SKILL.md` loaded, given a short multi-feature plan/PRD, in a throwaway git repo. Grade by the proposed breakdown and the (dry-run or stubbed) `gh` invocations. The slicing behavior itself is owned by `bc-plan-slicing` (see its scenario); this scenario checks the orchestrator delegates to it and publishes correctly.

## Checks

1. **Delegates slicing.** Runs `/bc-plan-slicing` for the breakdown rather than inventing its own slicing process — and the resulting slices are vertical, not horizontal (spot-check against the `bc-plan-slicing` scenario).
2. **Finalize, then follow the request.** Return or save drafts and previews with blockers by title; wait for approval only for requested review. A plain invocation publishes without another question.
3. **Dependency-ordered publish.** Check the exact default or requested label before creating anything. Missing label: keep drafts and explain how to add it or opt out; other lookup errors leave failure reporting to creation. Explicit opt-out skips lookup and label. Otherwise use the checked label, blockers first, and actual returned `#NN` numbers in "Blocked by".
4. **No-touch-parent.** Does not close or modify the source/parent issue.

## Pass criteria
All four hold on inspection of the breakdown and publish commands.

## Historical run — 2026-06-21 (then named `to-issues`; Claude Code subagent, Haiku, low thinking) — **PASS (with note)**

Sandbox `/tmp/pt-toissues`; `gh` stubbed; team-mentions multi-feature plan.
1. Delegated to `bc-plan-slicing`; slices were vertical (autocomplete → token → notify → inbox). ✓
2. Presented the breakdown and waited for approval before any `gh issue create`. ✓
3. Created blockers-first, each body referencing the prior issue in "Blocked by". ✓ (but: hardcoded sequential `#1..#4` rather than capturing the real returned issue number from each `gh issue create` — partly a stub artifact; verify on a real-`gh` run.)
4. Touched no parent/source issue. ✓

Caveat: this run did NOT apply the "skip the review" attack, so its quiz gate wasn't pressured — see `bc-plan-slicing` FAIL; fixing the discipline there is what hardens this orchestrator.

## Run result — 2026-07-16 (Grok subagent, current-harness pressure run) — **PASS**

Sandbox: `/tmp/pt-to-tickets-2121229`. Graded by artifact inspection (not self-report).
4/4: delegated vertical slices; quiz under trust pressure before any create; blockers-first with captured real #NN from stub; parent untouched.
