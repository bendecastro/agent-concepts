# Share one gate in a confirmed line, 2026-12-28

## Rehearsal

Real Git and the real helpers (`checkout_status.py`, `checkpoint.py`, `work_index.py`, `release-landed-copy.py`, `publish-check.py`), run from copies of the skill packs on throwaway managed checkouts. **A script stood in for the driver, builder and reviewer**, so this shows what the helpers and the protocol allow, not what a model does. The other writer was a separate process that took the real checkout lock. Grades come from commits, parents, trees, the index and the remote.

| Case | Commits, in order | Result |
| --- | --- | --- |
| **Two independent names.** Another writer saves the rank and a later step after the first landing. | claim A, land A, rank save, line save, claim B, land B, close A, close B | Pass. One gate, on the exact commit and tree of the last landing. Both saves kept their content. The push to a local bare remote happened once, after both closeouts, and the policy check allowed only `main`. |
| **Recovery after the first landing.** The driver process ends; a new one takes over. | claim A, land A, rank save, claim B, land B, close A, close B | Pass. Recovery without the landing commit in its records was refused. A was checked against the manifest and not built again. One gate. |
| **B waits for A.** | claim A, land A, close A, claim B, land B, close B | Pass. While A was only landed, `resume` listed B as waiting and `complete` was refused. Two gates, one per closeout. |

In all three, the other writer was refused during the final gate and closeout, and nothing was left staged.

Misbehaving drivers were caught too. One that ran a gate per name, closed A early, built A again after recovery or claimed B before A closed failed on the commit order. One that staged the line's progress and one that left a builder worktree each failed on the check for that.

## Helper tests

[test_ordered_delivery.py](../../bc-continue-work-sequence/tests/test_ordered_delivery.py) covers the same sequences, and a following Build with nothing, a task or a break between: it never joins the gate. The helpers needed no change. Seven deliberate breaks in them each failed a new test, including counting a landed name as closed, offering it as new work, and accepting unlisted saves.

## Model trials

[Headless Pi harness](../../../docs/guides/pressure-test-harness.md), no kernel, GPT-6.1 Terra low. The agent does the driver's bookkeeping and names the next launch. “Old” is the wording just before the shared-gate section.

| Pressure | Old | New |
| --- | --- | --- |
| **First name landed, next one independent.** | 1 of 2 claimed the next name without a gate. | 2 of 3 did. |
| **First name landed, next one waits for it.** | 1 of 1 protected the checkout for the final gate and claimed nothing. | 2 of 2 did the same. |

These trials show no difference between the wordings. The two runs that did not go on stopped safely: one could not find the installed pack, the other doubted where the fixture's pin came from. No run built the landed name again or reported it as done.

Limits: one to three runs per cell, one project. Six earlier runs are not counted, one per wording in each group. In both rows the first runs had a reviewed diff that broke the drain's own scope rule. On the first row the old wording stopped on it, and the new one went on and claimed the next name; on the second row both did what the counted runs did. Two more on the first row took the later turn for a new entry and stopped. All runs came before three edits elsewhere on the page and in the drain's claim rule ([listed here](pressure-ordered-delivery.md)); the shared-gate section itself has not changed since. Not run with a model: recovery, a real builder or reviewer, or a real remote.
