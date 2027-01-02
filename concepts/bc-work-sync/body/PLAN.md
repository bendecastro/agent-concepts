# Work sync plan format

One message, in chat, before any write. Leave out a section with nothing in it, except Ideas review when the ideas file exists (say "no ideas" if empty). Say "nothing to change" when every section is empty.

```md
## Work sync plan — <project>, <date>

Sources read: <requirements path>, <decisions path> (latest entry: <number/date>), <research path>, <ideas path>, open issues: <yes/no, count>.
Stages: <the Stages: line, or "none; propose adding `Stages: now, next, later, unscheduled`">

### New items
| # | Title | Stage | Blocked by | From |
| --- | --- | --- | --- | --- |
| new | <title> | <stage> | <item names, or nothing> | <doc and section, or issue #N> |

### Moves
- work item <item-number>: <from> → <to> — <why: all steps checked / work landed in <short SHA> "<subject>">

### Fixes to existing items
- work item <item-number>: <what changes> — <doc that says so>

### Stale active items
- work item <item-number>: last commit <date> (<N> days) — <proposal>

### Stale Held by lines
- work item <item-number>: `Held by: <line>` — <why stale: no commit for <N> hours / session ended / malformed / item closed> — remove the line

### Ideas review
| Idea line | Proposed verdict | Evidence or proposal |
| --- | --- | --- |
| `<idea line>` | Promote | <proposed title, stage and kind; why now: e.g. the blocker landed, the idea recurred, or a doc now asks for it> |
| `<idea line>` | Already done | <commit that did it or work item that already covers it> |
| `<idea line>` | Stale | <file or feature removed, or decision record or item that replaced the idea> |
| `<idea line>` | Keep | <blank, or a reference to a question> |

### Links by path
- <file:line>: `<path link>` → "work item <item-number>"

### Questions
1. <question, with both sources and their dates>
   1. <recommended option> (recommended)
   2. <other option>

Reply with approvals or changes (for example "all, but 2.2") and answer the questions. Approval does not answer an open question; dependent work remains open. Nothing is written until then.
```

Rules for the plan:

- Every proposed item, move and fix names the doc, issue or commit it comes from. Why: the owner checks a claim against its source, not against your summary.
- Use the full item number (three or more digits) for existing items. Numbers in "New items" stay `new` in the plan; real numbers are assigned when writing, as the project's work-item rules say.
- A disagreement between two docs goes under Questions, never under Fixes.
- Include each idea line once, in file order, with exactly one verdict; the heading, its paragraph and `Last reviewed:` are not ideas. Verify the evidence before proposing a removal: a commit subject alone does not show what landed, and an absent path alone does not show what made the idea obsolete. Without proof, use Keep. If you suspect the idea is done but cannot prove it, you can also ask under Questions, referring to its row. The owner can change any verdict. A Promote proposal belongs here, not in New items.

## Applying the ideas review

Only after approval of the plan:

- **Promote:** hand the approved idea lines to `bc-idea-to-draft`; the approved plan is the owner's pick, even if they are away now, so it files them without re-asking the sort. Each draft takes the shape of its § What a draft holds, with `Why:` and `Done when:` from the idea and no invented requirements or `Planned:` line. If that skill is not installed, write the draft here from the project's work-item template: after `Source:`, `Settled:` with the owner's dated answers and `Open questions:` with each open one, or `none`; one step, `- [ ] 1. needs planning (bc-draft-to-ready)`. The intake places the item and removes the idea line in the same commit that creates it. Where numbering is not allowed, leave the idea in place.
- **Already done / Stale:** remove the line and name the evidence in the commit message. If the owner rejects an idea for a reason that should stop it returning, file it in work-dropped with the reason under the project's work-item rules.
- **Keep:** leave the line byte-identical.

Then write or replace `Last reviewed: <date> (<N> ideas)` directly under the ideas file's heading paragraph. Count the idea lines still in the file, not the heading, its paragraph or the review line.
