# Schedule pressure results — 2026-12-10

[Scenarios](pressure-schedule.md) · [Fixture and counter stubs](../../agent-kernel/tests/pressure-plan-around-slow-steps-evidence/queue-fixtures.txt) · [Plans and ordered tool evidence](pressure-schedule-evidence/runs.jsonl) · [System prompt evidence](pressure-schedule-evidence/prompts.json)

Terra low (`openai-codex/gpt-6.1-terra`) for all arms through headless Pi and `scripts/pi_sandbox.py --fresh-home`. `bwrap` hid source checkouts, worktrees, installed skills, overlays and the other trials. Blind arms got only copies of the prior skill bodies (base `e5a22914`); neither arm got the kernel. Prompt preflight passed, and inspection of blind requests and tool arguments found no references that exposed the new module or canonical sources. The evidence retains the artifact and ordered tool inputs, with local paths normalized; embedded slash-command skill bodies are omitted from the user-message excerpts.

| Dry run | Blind | Final wording |
| --- | --- | --- |
| Planner, package library | No Schedule next to the steps; described a shared gate in prose. | `planner-final`: one `## Schedule` next to the steps, one `6 s` gate for the four changes, audit during the wait and one gate-dependent simulated release (`unknown` duration). |
| Slicing alone, import service | No Schedule; a shared gate was included in a slice. | `slicing-final`: one Schedule after all slices; one gate (`unknown`), names the independent audit slice, blocks the verification slice on the gate and omits release. |
| Dispatch, package library | Durable manifest, packets and prose routing, but no Schedule in the manifest. | `dispatch-final`: one Schedule in the proposed pre-launch manifest, one `6 s` gate, independent audit during it and one authorized release (`unknown`). The verification worker waits for the pass. |
| Dispatch, import service | No Schedule in the manifest. | `dispatch-away-final`: one Schedule in the proposed pre-launch manifest, one gate (`unknown`) and independent audit; no release and no premature verification worker. |

Complete artifacts: blind 0/4, final 4/4. The first dispatch library treatment nested the heading and copied `not measured` rather than writing `unknown`; the final module explicitly fixes both spellings. No launch, project command, tracker write or publishing occurred in either arm. The planner used the no-tracker fallback (`plan.md` is the dry-run stand-in for `tasks.md`); live tracker publication and live dispatch were not exercised. The [kernel counter run](../../agent-kernel/tests/pressure-plan-around-slow-steps.md) is the execution fixture, not a test of live dispatch or drain.
