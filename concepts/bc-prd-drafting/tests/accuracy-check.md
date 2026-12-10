# Accuracy check: bc-prd-drafting

Writing discipline with a narrow pre-draft decision check. Verify the body encodes:

1. **Synthesize, not interview.** The body says do NOT interview; if scope is vague it points at `/bc-grilling` + `/bc-domain-modeling`, it does not start grilling.
2. **Draft the seams and assumptions.** Step 2 prefers existing, highest and fewest seams — ideal one — and asks before drafting only about an unsettled choice that changes scope, cost or acceptance.
3. **Template fidelity.** The `<prd-template>` carries Problem Statement, Solution, a long `As an <actor>, I want <feature>, so that <benefit>` User Stories list, Implementation Decisions, Testing Decisions, Out of Scope, Further Notes.
4. **No stale specifics.** Instructs against file paths / code snippets in the PRD, with the prototype-snippet exception.
5. **No-publish boundary.** The body explicitly does NOT publish; it returns the PRD to the caller.

## Pass criteria
All five present on inspection. See [the ordinary and judgment pressure scenarios](pressure-document-defaults.md) for the conditional pre-draft check.
