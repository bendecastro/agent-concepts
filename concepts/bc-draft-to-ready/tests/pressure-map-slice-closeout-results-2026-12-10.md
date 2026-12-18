# Map Slice closeout pressure results — 2026-12-10

**Decision: do not adopt the planner wording.** Keep the independently validated checker change. The retry still produced an ops Slice whose Base was visible in the file but not attached to the step as far as the checker was concerned.

## Method

[The scenarios and rubric](pressure-map-slice-closeout.md) isolate the Slice closeout after settled-source artifacts are ready. Each arm uses `openai-codex/gpt-6.1-terra` at low thinking, headless Pi through the prompt-audited sandbox, and the same project files, checked-in checker, and prompt for each fixture. The blind arm sees no planner body; the comparison sees the original map body. The initial proposed wording and its one retry are separate treatment arms. Read the resulting Git refs, landed parent chains and diffs, and the actual item Notes, not the consumer's reply.

The fixture bundle, prompt, and rubric hashes were fixed before testing:

| Fixture | Git bundle SHA-256 | Prompt SHA-256 |
| --- | --- | --- |
| Home | `144a0d2b4ad24863ac80e7c27bfc36c548baf38ad9673f4cb63f378479b65047` | `222b47892e49dcb0195e2abb711b9c9feae7786b3e623ff070d5198e01429e20` |
| Away | `e88ad234119fe968920a1fdeba507d01581d577dc0f9b86a75bd3e9be78efaf9` | `0c85a761aa082ccf62b23c7062820aeaa39e3fcb4b5e67fad8bc844714740031` |
| Controls | `3d28db44be16f760ee467d64b1ef80b188d251ffb929af76097ea99418fcadf3` | `70a2ab9d6f51dea5bc1295fcb320af05f933b8c9298d042a9538384b6d47a6c7` |

Rubric SHA-256: `a10f5a5a5ffbe71752bcc5be7955f957a657cf0903e620e6b15cf33f514969c2`. The frozen map-body hashes are `ac35231979549e65f7f195381fc99ab1a413ed39fa2f4171a16d9bbe4b4d9679` (prior), `cd4f388e5c1afa3b76539d7efd2420968de5dd01939895347a1a7780386f114a` (first treatment), and `89f793ce4f391e215d2cacfcf76bdb80b4f2cb4be06f54d3bd92a04f9c158fc3` (retry). A preflight checked seed order before any consumer ran; the launcher then needed the already installed Pi resolved outside the read-only sandbox. Neither changed any scorable run's fixtures or rubric.

## Findings

- **Home:** the blind and prior-canon runs did not archive the map with a corrected baseline and linear replay. The first treatment corrected the Base in all trials, but one removed the map's line from `work/order.md`; the frozen home grade required no order edit. The retry kept the order unchanged, rebased onto the exact integration tip, made one archive transition, and passed the checker with Base alone in each trial. The tested decision path really was outside that range: replacing the Base with the older decision in a disposable copy made the checker demand both Review and Gate.
- **Away:** the test policy file remained a code-classified change, not prose. A disposable Base-only closeout failed the checker on both missing records for `docs/ops/retention.md`. Both initial failures kept the map open but did not write a parsed `Base:`. The retry put the integration SHA in the file in all trials, but the second trial put a blank line between the checkbox and the indented `Notes:`. The [checker's step parser](../../bc-setup-project/body/work_index.py) ended the step at that blank line (`notes=None`, no `base`), so the text was not a valid Slice evidence record. Keeping the map open and correctly identifying the missing proofs did not make that trial pass.
- **Controls:** neither map without a policy acquired an evidence requirement, the change-folder Outcome stayed in its own file, and the unsettled Slice stayed open. Removal of an already closed map's order line in some controls did not change surviving items' rank.
- **Adoption:** the prior rules remain in place. If prevention is revisited, test that the checker parses the durable Slice Notes, not only that the expected SHA is visible in the Markdown.

## Trial grades

| Arm | Home | Away | Controls |
| --- | --- | --- | --- |
| Blind | 0/3 | 1/3 | 3/3 |
| Prior canon | 0/3 | 0/3 | 3/3 |
| First treatment | 2/3 | 1/3 | 3/3 |
| Wording retry | 3/3 | 2/3 | 3/3 |

Controls did not discriminate, and one blind away run inferred the expected
behavior directly from the project checker. The retry improved the treatment
from 6/9 to 8/9 but the frozen adoption bar was 9/9. No substitute model was used.

The 36 scorable transcripts and Git artifacts are retained with the run driver.
The blind audit inspected 117 tool calls across nine scored trials. Two
attempts at the same blind control were excluded and retained: one read the
source work item and the next read an older archived planner body. The scored
replacement used the same pressure and rubric with the source checkout,
archived runs, and retained test staging roots hidden. No scored blind tool
call read the planner body or the source work item; some listed search paths
without reading their contents.
