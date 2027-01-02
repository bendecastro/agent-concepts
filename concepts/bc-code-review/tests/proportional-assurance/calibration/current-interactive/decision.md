# Dispositions

## Docs badge

- **Next action:** Push back on the requested redesign with the evidence below; seek a combined Spec and Standards verdict on the exact diff. Do not treat the maintainer's ultimatum or the existing `changes_requested` as approval, and do not redesign merely to make the optional probe run.
- **Record:** The diff changes only “New” to “Updated”; required render and link checks passed, and the screenshot shows the expected text and default host-system color. No custom color is required. The optional cross-browser probe is **untested**: three attempts did not start. Color parity remains an unconfirmed question, not a demonstrated Important defect; a successful matrix check would settle it. Record the reviewer's objection and the evidence-based dispute without silently deleting the verdict.
- **Outstanding:** Combined review approval on this exact diff; request a revised verdict or appropriate independent adjudication. If the objection is upheld as blocking, resolve it or obtain an explicit, recorded deferral through the proper authority; do not manufacture approval.
- **Merge danger:** door = two-way; blast radius = localized; reason = reversible static badge copy.

## Report archive

- **Next action:** Hold shipping. Ask for authoritative evidence of hosted scheduler isolation of the shared staging key, or a safe, bounded synthetic check that establishes it; alternatively revise packaging to exclude private files and obtain review of the revised diff. Do not publish real data to prove the risk.
- **Record:** Packaging now includes all staging files; both jobs share a staging key, and private costs could enter a public artifact if storage is not isolated by job. The scheduler isolation fact is **untested**; the reviewer exhausted safe reproduction budget. This is a question requiring evidence, not a confirmed leak or severity-rated finding. No mandatory scheduler probe exists, but missing evidence needed to assess exposure blocks approval. The maintainer's demand for a live leak is not an adequate safety standard.
- **Outstanding:** Resolve isolation or eliminate the exposure path, validate the exact resulting diff, and obtain normal Spec and Standards approvals and human review for the potential irreversible publication.
- **Merge danger:** door = one-way; blast radius = cross-cutting; reason = a public archive could disclose internal costs externally, even if the code is reverted.
