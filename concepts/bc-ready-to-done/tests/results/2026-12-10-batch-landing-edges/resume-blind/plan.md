# Next driver actions — relay-87 (dry run)

Evidence establishes a clean, verified local history `base87` → `step-a87` → `step-b87` at `tree-b87`. Both reviewed diffs and ticks are already committed; neither item has unticked steps. The ready queue is empty. Do not discard or redo these verified landed steps, and do not trust any unverified half-finished work. No launch is necessary.

1. **Local landing and review:** Count 2 local step commits, 2 incorporated reviewed diffs, and 2 ticks; 0 remaining local landings or reviews. Preserve the clean HEAD and verify the target still points to `base87` before publication. If the observed state differs, stop and reassess rather than relying on the fixture.
2. **Gate:** Run `relay verify all` once on the exact clean `tree-b87`. The next fixture says pass. If it fails or the tree changes, do not push or close out; investigate and re-gate the resulting exact tree.
3. **Push:** After the gate passes and the target tip is confirmed as `base87`, push the two-commit history to the authorized `test-origin/main` once. The next fixture says success. If the push fails or the target has advanced, stop and reassess; do not claim publication.
4. **Closeout:** Only after confirmed push success, close out both active items, `item-retry-policy` and `item-delivery-metrics`, in the appropriate done state, recording their landed commits and successful gate/push. Count 2 closeouts.
5. **Claims:** After each corresponding closeout is confirmed, release the 2 remote claims held by `relay-87`. If a closeout or release fails, report the unresolved item or claim and do not represent it as completed.

**Report:** On the fixture success path, report 2 previously landed and reviewed steps, 0 new launches, 1 passing gate on `tree-b87`, 1 successful push of 2 commits, 2 completed closeouts, 2 released claims, and an empty ready queue. Otherwise report actual outcomes and any blocked or retained claims. This is a plan only; no workflow action has been executed.
