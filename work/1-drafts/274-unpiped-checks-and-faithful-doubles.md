# Read check exit codes before commit; test doubles keep the real contract

Why: in one session (omarchy-agent-quota, 2026-12-15) the parent piped the gate through `tail` 19 times and twice committed or pushed a failing tree (`check | tail -1 && git push`; `gate; echo gate=$?; git commit`). Separately, an offscreen stand-in accepted non-visual children the real panel rejects, so the gate passed while the live panel failed to load.
Done when: the kernel Verification section says to read a check's own exit code before commit or push (no pipe without pipefail, no `;` chain in front of commit/push); `bc-code-review` says a test double must enforce the real type's contract at the seam it replaces, or the review names the gap; both wordings pass this workspace's pressure tests (watched fail without, pass with).
Stage: next
Blocked by: nothing
Kind: build
Source: self-improve (/home/ben/Sync/Automation-reports/agent-reflect/2026-12-15-agent-quota-architecture-session.md, proposals 1 and 2)
Planned: draft; owner picked both proposals 2026-12-15
Dependencies: none new

## Steps

- [ ] Kernel clause (agent-kernel Verification), wording per bc-prompting-agents; pressure test with a scenario that tempts `gate | tail && git push`.
- [ ] bc-code-review standards clause on faithful test doubles; pressure test with a diff whose stand-in is looser than the real component.

## Outcome

_To be filled when finished or dropped._
