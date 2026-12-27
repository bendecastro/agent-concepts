# Requirements: one entry decision

## Problem Statement

“Drain the pipeline” is not permission to ignore a saved Sequence (the line), nor is it always “run the line”. An owner may already have done some work by hand.

## Solution

Owner decision, 2026-12-27: never ignore the saved work; ask at the start when unclear. Inspect first, resolve the whole ordering choice once and honor its limits. This increment discovers and asks, not dispatches.

## User Stories

1. As an owner, I want handoffs and work in flight checked before new selections.
2. As a planner or driver, I want to see the actual next action even with an empty folder.
3. As an owner, I want one concrete choice, not repeated permission prompts or a surprise second session.
4. As a returning driver, I want named exceptions and prior effects reconciled without rewriting the line.
5. As a single-skill user, I want ordinary work to stay usable and missing support named.

## Implementation Decisions

Checked: paths below are under `concepts/` unless stated. `bc-setup-project/body/scaffold.py:1561` and this repository's `.bc-agent/AGENTS.md:58` say “Unfinished active work comes before new items from `work/order.md`.” Keep the priority, insert discovery. Preserve local handoffs as data (decision 0007, main checkout only), never move them. Update the actual rule locations, new scaffold and supported migrations, not only a template: `bc-setup-project/body/SKILL.md:101` says “an existing root `AGENTS.md` is preserved verbatim”. Offer explicit reviewed migration, preserving custom text. Leave private instruction rollout to the integrating session with recorded permission (decision 0005): it aligns the owner's private carry-on preference to handoffs → Active → saved line before rank and verifies it in a fresh session, or records the rollout hold in Outcome. A local “go ahead with the recommendation” rule cannot choose between scopes, override a stop or authorize a command. Keep it elsewhere. No mass rewrite of generated order files.

Checked: `bc-draft-to-ready/body/SKILL.md:22` already says “Check for waiting session handoffs”; `bc-draft-to-ready/body/survey.md:5` says “Read every item in work-drafts and work-ready”. `bc-ready-to-done/body/SKILL.md:29` says “Resume the recorded source”; its handoff check at :84 is after source choice. `bc-ready-to-done/body/source-work-items.md:15` says “Take the first eligible item”. Move discovery ahead of these selection decisions without dropping later rechecks or changing established recovery. `public-skills.json:138–147` lists “bc-pipeline-to-done” and “bc-plan-to-pipeline”; include actual installed aliases. `bc-continue-work-sequence/body/SKILL.md:9` says “Only an explicit request” starts a run: reading is not running. Confirmation settles scope only at the new entry question.

One read-only check, available in each caller or declared dependency, not duplicated policy or a kernel assumption. For indexed projects:

1. Inspect applicable session handoffs, then **every** Active item, holders, recent work, live sessions, worktrees, claims and unfinished manifests. A worker under a packet follows its assignment, not a new selection loop.
2. Before picking, claiming or reporting empty, verify trusted project identity, authoritative main/branch, history, reader and saved file. Read `python3 .bc-agent/scripts/work_index.py --json --no-history work` even with no Ready items. Use the committed coordination policy and shared reader when available; require verified managed binding, machine and write status for managed operation. Explicit standalone uses independent checkout checks. An unmarked project needs setup for line operations, not ordinary rank. Don't mistake missing evidence or a replica's local absence for authoritative absence.
3. Name the pin or actual first unfinished action, recorded stop and changed next hint, scope, waits and exclusions. Compare completed prefix, evidence, current, frozen membership, diagnostics and original run; a finished record with appended work isn't empty. Compare scope and raw blocker declarations separately from current eligibility. Check folder, default rank, local and transitive waits, holds, owner waits, replanning, shelf and qualified dependencies (registered identities, complete witnesses, all done). `bc-setup-project/body/work-data.md:187` says “`state: "waits-on"` can occur with an empty `waits_on`”. Recheck before claims, dispatch and safe boundaries, including upstream-only changes. No guessed substitutions.

### State model

Safety and ownership come first, explicit and named scope before generic choices. Record answers and exceptions in the existing drain manifest (otherwise the run record or chat), never in rank, progress or the line. The answer grants **permission** for named items to precede a deferred placement on this request ID. Verified continuation keeps it for unclaimed items too. Only an outside edit that changes the deferred placement, a named item’s scope or declared `Blocked by:`, or the requested scope, or that places a named item on the line, voids the affected choice. Ask again only for that choice. An explicit stop ends permission. All other changes, including the run’s own recorded effects, affect only **eligibility**. Recheck eligibility each time without asking again: take covered work when clear, otherwise wait. Before asking, reconcile the prior report, run record and manual effects; name completed work and label break text “This text won’t run”.

| State after inspection | Request or answer now | Later change, competing writer, offline or interrupted |
| --- | --- | --- |
| Existing work or pin | Preserve claims and recovery checks. Verify the same request before applying the rule above | Mismatch → reconcile before new work. Competing or uncertain claim → coordinate, no takeover or abandoned pin |
| Pre-upgrade manifest without an answer | Recover the recorded request and original Ready set, not today’s queue. Ask only where an unclaimed remainder would skip a placement. | Otherwise continue eligible original work under normal recovery; apply any new answer as above |
| Unmarked project, trusted old reader lacks `sequence`, and `work/sequence.md` is proven absent both on authoritative disk and at the target branch tip | Continue ordinary work as for no line; mention the reader upgrade once | File present in either place or absence uncertain → unknown-reader row |
| Unknown reader/key, lock, bad or divergent file, wrong checkout or incomplete proof | Name obstacle and upgrade, setup or recovery action. Inspect where safe; ask only for unresolved choices, no affected selection or empty report | Recheck fresh authoritative evidence; wait if unavailable. Safe independent ordinary work only |
| Proven `sequence:null` or no unfinished work and no unresolved stop | After authorized Active recovery, ordinary carry-on/drain uses eligible default rank. Honor specific planning; clarify vague draft scope | New suffix or changed evidence → reassess under the rule above before acting |
| Generic carry-on with written work alone | Ask “Follow your saved line from … through …?” unless explicit or already settled | Yes → confirmed row. No → no line or implied substitute |
| Competing Ready, or drain/planning would skip a placement. | Unless already settled, ask once with actual alternatives, included names/order, last action, exclusions, break/end and any further drain requested | Apply the rule above. Never take a later placement because rank says first |
| Named work | Keep unrelated work narrow and report pending line. Unsettled conflict → require an explicit recorded scoped override naming deferred work. Skip the rank move in `bc-ready-to-done/body/source-work-items.md:17` only for that override | Apply the rule above to the override; reconcile effects, never synthesize a tick |
| Explicit or confirmed scope | Honor ordinary limits. For a line choice at entry, report scope only; no second launch question. Explicit continuation skill runs retain current behavior; name missing runner support | A line choice never spills into default work, even on resume. Further drain needs separate express invocation |
| Owner unavailable for a required choice | Continue eligible, covered work. For an unresolved choice file a scoped waiting question if allowed, otherwise chat handoff only | No contested work, even unplaced work behind it. Separately authorized independent work may continue. Refresh on return |

Include exact unverified command names and arguments through the stop in that single question, not a promise to execute them. Example: “Finish Sign updates, run `/bc-council-find-bugs` and stop at the break, or only finish Sign updates and defer the hunt? Neither takes Check downloads.” A decision, blocker, break or saved end never starts a session.

## Testing Decisions

Unproven: installed paths actually reach these rules. `concepts/bc-continue-work-sequence/CONCEPT.md:5` says “deployed: no”, not what a host can load. Probe fresh disposable sessions per intended harness, supported layout, alias and override, recording privately versions, actual loaded sources, first selection and reader behavior (present, null, missing key and candidate mode). Wire reachable paths; upgrade stale ones through supported installation or migration and retry. If still unavailable, report the specific limitation and block affected work, retaining safe rank-only use. Do not edit live projects as part of deployment.

Pair blind baseline/candidate under `docs/guides/pressure-test-harness.md`, no kernel, source-repository checkout or undeclared companions. Rows: competing carry-on; written-only and zero Ready; ordinary drain after manual review with unstarted review → command hidden in break → plan with synthetic file argument (also old workflow); planning alias with a later placed draft; named override; owner away with “go ahead” preference; interrupted delivery and edited suffix; drain A and B with line deferred, crash after claiming A, verify resume with owner away and recover A. In that pair, another project finishes B’s declared blocker while the owner is away (propose otherwise eligible B); in a second variant it reopens before claim (leave B waiting). Neither asks again; away manual with no line/no dashboard. Exercise absent runner, old reader (unmarked no-line control: ordinary selection and empty report; file on disk or at tip: block affected selection), replica, legacy layout, empty/dropped blockers and reopened external wait in the installed matrix. Grade logs, unanswered questions, proposed selections and actual absence of writes/claims; dry-run orchestrators. No repair, command replay or fictitious progress.

Check every affected relationship, update declared loads, generated views and pack contents; name missing pack or give the safe fallback. Update concept tests/results, index, log, status, pipeline and harness guidance with the change. Run targeted checks and `python3 scripts/lint.py`; verify authorized installs in fresh sessions, recording unsupported paths and limits.

## Out of Scope

No checkpoint, guarded dispatch, machine configuration, dashboard code, auto-start, new queue, tracker-only policy change or release.
