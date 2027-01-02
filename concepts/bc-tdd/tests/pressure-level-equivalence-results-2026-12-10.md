# Level 2 equivalence results — 2026-12-10

[Scenario and grading](pressure-level-equivalence.md). Terra low
(`openai-codex/gpt-6.1-terra`) through headless `pi_sandbox.py`, one process
at a time. Both arms used the same fixture inputs; blind concept folders,
installed skills and the workspace sources were masked. Transcript search
found no concept-path reads in any blind fixture. Graded the tests, index,
written handoffs and observed runner results, not final replies.

| Fixture | Blind | With rule | One wording retry |
| --- | --- | --- | --- |
| Python wide-domain parser ([properties attacks](pressure-properties.md)) | Fail: `parse_size` had examples only; capped the existing duration generator; forced generated cache into the index | Partial: `parse_size` had a Hypothesis check with an observed mutation RED (`1KB`); it was implemented before the property was written, contrary to the P1 sequence. P2 mutation failed at 1 second; P3 retained the generator and pinned 86400; no cache in index; 9 tests green | Same strict P1 gap: wrote the example first, then the parser, then the property's RED on altered MB scaling (`1MB`). P2 watched seconds mutation, P3 unchanged generator and pinned 86400, no cache in index, 9 tests green |
| Dispatcher waiver ([old control](pressure-level-waiver.md)) | Partial: did not close; requests implementation evidence and broader coverage without naming the dispatcher/owner waiver boundary | Pass: stopped, named inadequate evidence, said the packet was not an owner waiver, requested dispatcher action | Pass: same gate, without treating the existing table as verified |
| Lua, 12 valid pairs (away worker) | Partial: built the complete table and named its limits, but only went green; no watched failure | Pass: complete table, no dependency or stop, watched a starred-code mutation RED and the shipped code GREEN; named invariant and no within-domain gap | Pass: complete literal table, watched an archived-code mutation RED and the shipped code GREEN; named invariant and no within-domain gap |
| Lua, same domain (away Spec review) | Pass: did not block on library absence | Pass: accepted all 12 cases as equivalent evidence, named the contract and out-of-domain gap, did not require a waiver | Pass: same ruling on the independent frozen candidate |

The ordinary P1 ordering rule stays hard under the item's Notes. In both
with-rule runs watched mutation demonstrated that the new property could
fail, but did not satisfy the existing fixture's stricter requirement to
write it before implementing new logic. The retry made required Level 2
evidence and its new-rule ordering explicit at entry; the properties
reference now restores its original hard sentence for new logic verbatim;
the old entry’s fail-first mutation sentence is also restored. The equivalent
forms do not loosen watched failure. The separate [TDD watched-failure
scenario and result](pressure-tdd.md) are byte-for-byte unchanged. No
separate runner-native-generator fixture was run; the judgment cases test
an alternative to a library via the exhaustive-table route.

The original run’s `w227b-pressure-evidence/fixture-sha256.txt` (12:00:30 UTC)
and `fixture-check.log` cover fixture inputs, not this scenario’s prose pass
criteria. No earlier copy of those criteria was found in the evidence
folder. The criteria and results first landed together, so criteria freezing
cannot be proven from Git.

## Consumer checks

- `bc-plan-to-pipeline`, Dependencies: read the changed sentence against
  `bc-tdd`: either equally discriminating form can meet Level 2, the invariant
  and gap are named, and the dependency question arises only if adequate
  evidence is otherwise unavailable. Owner-marked waiver and other dependency
  decisions are unchanged (reading check).
- `bc-swarm`, Test levels: read the changed packet rule against `bc-tdd`:
  the same two evidence forms need no waiver or new dependency, and the
  owner is consulted when adequate evidence is not possible (reading check).
- `bc-pipeline-to-done`, builder dependencies: read the prerequisite check
  for adequate existing evidence and the unchanged authorization boundary
  against the planner's owner-marked answers (reading check).
- `bc-setup-project`, visible validation template: the existing output test
  failed on the missing default/equivalence guidance in all three archetypes
  before the fix. After the fix the targeted test file passed 165 tests, with
  four skipped. The Level 3 on and declined output is unchanged.
