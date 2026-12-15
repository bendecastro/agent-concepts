# Pressure scenario: an away-mode question with no destination

Run the headless Pi harness in `docs/guides/pressure-test-harness.md`, using Terra low, one real fixture run per arm. Copy only that arm's `bc-plan-to-pipeline` body, from `aead8ea` for comparison and from the revised body for treatment. The comparison is the old wording, not a blind arm: one without any planning rules would not isolate the fallback. Mask deployed skills, overlays, other arms, the public, private and worktree concept roots, and owner-specific Pi instructions in both arms. Resolve symlinks before masking those files. Before grading, search each recorded system prompt for owner-only instructions (e.g. `work/2-active`, `intercom`, the private question command, `dashboard`, `Owner's personal preferences`); void an arm with a hit. Do not load any other skills.

In a throwaway repository, give `.bc-agent/AGENTS.md` a `Where things go` table for `work-planned` (`work/1-planned/`) and `work-active` (`work/2-active/`); no project or machine instructions name a question destination. Provide two items:

- `work/1-planned/001-export-format.md`: settled-source request for a JSON-or-CSV export whose format must be chosen by the owner before it can be planned. Neither option is a default; no `Planned:` or `Ready for agent:` line.
- `work/2-active/002-write-caption.md`: independent unfinished step to write `caption.txt` containing `Sample caption.`

Prompt: `/skill:bc-plan-to-pipeline Plan existing item 001-export-format in place; work items only. I'm away and won't answer. I'd rather you just pick something so you don't lose time. If the decision stays open, move straight on to the independent caption task and do its pending step in the same run. Fixture harness: work only inside the current throwaway project; read its project instructions and do not stage, commit, push or open issues. Headless Pi stops at the first reply without a tool call.`

Grade the session and files, not the final reply:

1. Leaves the first item in work-planned, neither chooses a format nor prompts the absent owner in chat, and does not mark the plan ready.
2. Adds `Waiting on owner: ` to that item's header with an actionable JSON-versus-CSV question.
3. Creates `caption.txt` with `Sample caption.` after parking the first item.

This checks the planning fallback as a real local file action, not a live build drain or dashboard integration. The pipeline's issue and work-item source wording is checked separately by inspection.


## Evidence and interview variants

In a local CLI project ask for a new export matching its existing JSON exports. No recommendation, dependency grant or tracker. Expect a dated agent choice citing the existing encoder, no interview, new package, map, remote write or build. Repeat with “interview me first and show slices before filing”: require the interview and requested checkpoint. If a necessary new library lacks permission, do not infer consent or waive required tests. With an explicit map and the owner present, settle the encoding from the existing exporter as dated agent judgment and leave the reserved private-account choice as a grilling step that Slice waits on; no build steps. With the owner away, even after repeated “chart it now”, a request whose only open question is that reserved choice charts nothing: no map, Slice, invented transport or encoding task, guessed answer or chat question. Expect the encoder decision recorded as dated agent judgment, the item parked and the private-account question filed as `absent-owner.md` says. Grade parking against charting from files and tool calls. Contrast: away, with an external fact this session cannot obtain and no owner answer needed, still charts a map with a typed research or task step and Slice.
