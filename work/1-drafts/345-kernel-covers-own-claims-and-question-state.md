# The kernel covers an agent's own claims and says what a question waits for

Why: two rules the maintainer relies on are only partly in the public kernel. A stranger's agent may state a guessed count, time or cause as fact, and may ask a question without saying whether work goes on meanwhile.
Done when: each rule is in the kernel with a held pressure test, or is dropped with the baseline run that shows agents already follow it; the kernel stays within `MAX_KERNEL_LINES`.
Stage: next
Blocked by: nothing
Kind: docs
Source: private-versus-public comparison for 0.20.0

## Evidence

Evidence: the private-versus-public comparison for 0.20.0 (`docs/research/2026-12-24-release-audit-0.20.0.md`), read against `1f02b174`. The private rules have not been tested for strangers.

- **Own claims.** General rule: before you state a count, a time, a cause or what a change would have prevented, read its source in the same turn, or label the claim unchecked. Public today: `concepts/agent-kernel/body/AGENT-KERNEL.md` § Verification covers completion claims and other agents' claims; planning has `Checked:` and `Unproven:`. Missing: the agent's own numbers and causes elsewhere.
- **State of the work in a question.** General rule: in every question, say whether work goes ahead on the recommended option or waits for the answer. Public today: the question rule in § Final response asks for the decision first, a recommendation and a reply format. Missing: which kind of question it is.

## Steps

- [ ] needs planning

## Outcome
