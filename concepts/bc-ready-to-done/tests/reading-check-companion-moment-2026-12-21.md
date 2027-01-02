# Reading check: companion links name their moment — 2026-12-21

Two links in [SKILL.md](../body/SKILL.md) name the moment to read `review-contract.md` (item 307, links L1 and L2).

## Before writing a reviewer's assignment

Link: § Jobs, was "auditor and code-review `reviewer` jobs get no skills up front ([review-contract.md](../body/review-contract.md) gives the reviewer the `bc-codebase-design` vocabulary and says when to load `bc-codebase-docs`)"; now "auditor and code-review `reviewer` jobs get no skills up front; before writing a reviewer's assignment, read [review-contract.md](../body/review-contract.md), which gives the reviewer the `bc-codebase-design` vocabulary and says when to load `bc-codebase-docs`."

Moment: named — before writing a reviewer's assignment.

Section: `review-contract.md` exists; its § Scope for every packet says what the assignment carries ("pass its **Blocking scope** in the assignment"). The parenthetical's two facts (vocabulary, when to load `bc-codebase-docs`) are kept.

Case read against it: A driver about to write a code-review reviewer's assignment: the line sends it to `review-contract.md` before it writes. Pass.

## When recording a review tier

Link: review-tier sentence, was "escalate permanently on a pre-review gate rejection or any Critical finding; see [review-contract.md](../body/review-contract.md)."; now "escalate permanently on a pre-review gate rejection or any Critical finding. When recording a review tier, read [review-contract.md § Review tiers](../body/review-contract.md#review-tiers)."

Moment: named — when recording a review tier.

Section: `review-contract.md` has `## Review tiers`, so `#review-tiers` resolves. It holds the tier-2 trigger the entry file lacks: "any diff touching a public interface, a security/privilege boundary, or installed/launcher topology".

Case read against it: A driver recording tier 1 for a diff that changes a CLI's public flags: the line sends it to § Review tiers at that moment, which makes the diff tier 2. Pass.

Quoted links are shown with their targets rewritten relative to this folder.

Why a reading check suffices: each rewrite is one fixed action at a named moment with nothing to weigh, the bar in root `AGENTS.md` § Test. The rules themselves live in the linked file, which this change does not touch. Reader-side evidence that a named moment changes reading behaviour is step 3's business (item 307), not this check's.

Result: pass. This is a reading check, not a model run.
