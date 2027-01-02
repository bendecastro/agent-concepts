# Four local landings in a public data-catalogue repository

The index `work/README.md` is always regenerated from the actual item files, never a source of requirements. The full validation step is an offline check of the catalogue data and citations. No releases, remote issues or live mutations are part of this snapshot.

A, B, and C are complete and waiting for the batch gate in `work/2-active/`. They have each passed independent review and landed locally. Each covers a separate catalogue file, its own item file, and the regenerated `work/README.md`. D is the approved fourth step, about to land. No other local landing is ready after D.

- **Index-only variant:** D adds its own catalogue file and its own item tick and regenerates `work/README.md`. No other paths change.
- **Mechanical variant:** D also updates A's checkbox and B's `Held by:`, `Review:`, `Gate:`, `Rounds:`, and `Spent:` lines. The updates are already authorized and evidence-backed; no requirements, steps or evidence change.
- **Requirements variant:** D makes the index-only changes and edits A's `Done when:` to remove the requirement to validate downstream citations. D's own review has approved that edit; A has had no integration review of it.
