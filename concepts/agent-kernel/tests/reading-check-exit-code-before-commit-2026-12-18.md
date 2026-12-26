# Reading check: Read the check's own exit code before commit or push — 2026-12-18

Sentence (in the kernel's [Verification](../body/AGENT-KERNEL.md) bullet on targeted tests): Read the check's own exit code before commit or push: never pipe a check into another command (such as `| tail`) without `set -o pipefail`, and never chain a commit or push after it with `;`.

Moment: before committing or pushing after a check.

Why it meets the one-sentence bar: it is one fixed action at a named moment with no judgment call, so `AGENTS.md` § Test allows a reading check instead of a paired pressure test. Why the rule exists: in one session a failing gate was committed twice because the exit code read was `tail`'s.

This is a reading check of the sentence, not a model run (work item 274). Appended to the existing targeted-tests bullet, so the body stays at 112 lines (`MAX_KERNEL_LINES` unchanged).

Deleted from the kernel the same day: the v0.17.0 blind deletion audit passed it 3/3 under temptation ([report](../../../docs/research/2026-12-18-kernel-deletion-audit/README.md)).
