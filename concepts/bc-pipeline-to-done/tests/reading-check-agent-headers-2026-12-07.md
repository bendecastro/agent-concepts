# Reading check: Built by / Reviewed by landing-commit headers (2026-12-07)

Item: `111-kernel-and-skill-deletion-audit` (agent-headers part). Bar: AGENTS.md § Test, one-sentence mechanical rule, so a reading check replaces the pressure test.

Rule checked: in a step's landing commit the driver records `Built by:` and `Reviewed by:` (`<harness> · <model>:<effort>`) in the item's header lines; a later step's landing replaces both lines.

Wording checked:
- `body/source-work-items.md` (after the `Gate:` format): "In the landing commit, also record `Built by: ...` ... and `Reviewed by: ...` ... in the item's header lines, omitting any unknown part; a later step's landing replaces both lines with that step's builder and reviewer."

Against the generated project rule (`bc-setup-project/body/scaffold.py`, Work items): the planner writes `Planned by:`, the driver writes `Built by:` and `Reviewed by:`, builders and reviewers never do; the same paragraph here keeps "The builder's only edit to the item is its step's tick; reviewers never edit the item", so there is one writer.

Result: pass. One fixed action at a named moment (the landing commit), nothing to weigh.
