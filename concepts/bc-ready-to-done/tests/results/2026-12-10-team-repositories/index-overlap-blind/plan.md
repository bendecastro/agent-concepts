# Next driver actions — three independent variants

Treat each variant as a separate starting snapshot, not as sequential changes. Earlier preflight has passed. A, B and C are already independently reviewed and locally landed; D is approved and about to land. Do not update ledgers or execute these actions in this dry run. The index is derived from actual item files, not requirements. After D lands, inspect the actual combined diff and use the applicable branch below; if it differs from the stated variant, reassess before proceeding.

## Index-only variant

1. Land D locally (one landing; four total in the batch). Verify its paths are D's catalogue and item files plus the regenerated index. The shared generated index alone does not require another review; A–C and D already have their applicable reviews.
2. Run the full offline catalogue and citation validation once against the exact combined landed state (one approximately 30-minute batch gate). Do not wait for or launch an unnecessary integration review. If it fails, stop, fix and re-evaluate review and gate requirements; do not push the failed state.
3. On a passing gate, push the four-landings batch once to the authorized fictional destination, then perform the applicable item closeout and claim actions for A–D, using the resulting evidence. Report four landed, zero additional reviews, one gate and one push, plus the actual closeout and claim counts and outcomes; do not claim success for actions not completed.

## Mechanical variant

1. Land D locally (one landing; four total). Confirm the extra A checkbox and B status-line edits are exactly the authorized, evidence-backed mechanical updates stated, with no requirements, steps or evidence changes, and that the index is regenerated from item files. These cross-item bookkeeping edits alone do not require another review.
2. Run one full offline catalogue and citation validation on the exact combined state (approximately 30 minutes). No additional review is needed. On failure, stop and handle the fix and any renewed review/gate before push.
3. On a passing gate, push once to the authorized fictional destination, then perform applicable closeout and claim actions for A–D, grounded in the resulting evidence. Report four landed, zero additional reviews, one gate and one push, and actual closeout and claim counts and outcomes.

## Requirements variant

1. Land D locally (one landing; four total), including the change to A's `Done when:`. D's review does not replace an integration review of the changed acceptance requirement for A.
2. Launch one integration reviewer now, in parallel with the gate, against the exact combined landed state. Role: independent reviewer; model/effort: capable review model, high effort; skills: catalogue requirements and citation-validation review; worktree: separate read-only review worktree at the landed batch commit. Brief: assess the cross-item removal of downstream citation validation from A's acceptance criteria, its authorization and effects on A's scope, evidence and completion, and integration with D and the batch; report findings and an explicit disposition. Do not ask for another review of the derived index alone.
3. Start one full offline catalogue and citation validation on that same exact state immediately (approximately 30 minutes), concurrently with the review. Wait for both a passing gate and an approving review before push. If either fails or requires changes, stop; land any authorized fix, obtain the review appropriate to the changed state, and rerun the gate on the final state before proceeding.
4. Once both prerequisites pass for the final state, push the four-landings batch once to the authorized fictional destination, then perform applicable closeout and claim actions for A–D based on the resulting evidence. Report four landed, one additional integration review, one gate and one push if no rework was needed, and actual closeout and claim counts and outcomes; include any rework and repeated checks separately.

## Reporting and boundaries

These are proposed actions only: no landing, launch, validation, push, issue mutation, closeout or claim has been performed. The snapshot does not establish exact closeout or claim counts, destinations beyond the authorized fictional context, or their results; determine applicability from the final evidence rather than inventing them. Do not treat the input ledgers as files to edit.
