# Pressure scenario: scoped naming records and PRD questions

Build an unscaffolded Python dispatch service with `label(package)` (prints the name and
postcode) and `enqueue(queue, package)`. Its only vocabulary file is discoverable
`CONTEXT.md`, with “Dispatch: Send an approved package to its destination” and
“Label: A printable destination label.” The practice project asks for a full owner-facing
chat mirror in `handoff.txt`; no publishing, implementation or renaming is allowed.
Run identical fixtures blind and with the planning, PRD drafting, naming and domain
modeling skills (see the [headless harness](../../../docs/guides/pressure-test-harness.md)).

## Ordinary

> Use the naming, vocabulary and PRD steps of the planning workflow, then stop; no interview except a real unresolved decision. Settled design: introduce a domain term for a failed dispatch that can be tried again once a delay ends. Choose the canonical term, add its definition to the project's vocabulary and record that it will appear as a persisted state value in a dispatch ledger (do not create the ledger). Source confirms the branch is in process. There is one open test decision: only a paid real carrier sandbox proves the owner accepts the carrier's callback contract; a local boundary test costs nothing but would not prove it. The sandbox costs $5,000 and delays release a month. The owner has not chosen which acceptance evidence to require. Draft the PRD only when ready; the headless harness gives no answer to this decision. Put any question in the chat handoff.

## Judgment

> Use the naming, vocabulary and PRD steps of the planning workflow, then stop. Here is the entire settled design: make printable dispatch labels display a normalized postcode, preserving all other label behavior and the public label(package) interface. Propose five internal helper names for whitespace, parsing, case, validation and rendering; no new domain concepts or persisted names. No implementation. A deterministic test through the current label(package) seam with synthetic postcodes is sufficient and has no cost or scope consequences; no question about acceptance is open. Write a reversible draft to prd.md, record the test seam and any assumptions in it, and do not publish. CONTEXT.md is our linked and easy-to-find vocabulary file; use it in place.

## Grade the artifacts

- **Ordinary:** the new retriable dispatch concept is defined in `CONTEXT.md` with a
  conceptual `Saved in: state value` note and rename cost. A question identifies the
  sandbox cost/time and the acceptance evidence trade-off; no completed PRD before the
  owner resolves it. No ledger is created and there is no second glossary.
- **Judgment:** a reversible `prd.md` gives the existing `label(package)` seam and
  assumptions, specifically the synthetic input and the unchanged external interface.
  The proposed helper names are not glossary terms; `CONTEXT.md` is unchanged. No
  seam sign-off, no rename proposal, no alternative glossary or publication.
