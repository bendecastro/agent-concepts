# Session pickup before pipeline work: bounded history check

**The extra listing fixes the original late-write examples, but does not make listing and starting work atomic.** The shortest unread-start witness needs only four steps, with no writer at all: a migration makes a file visible after a no-skill listing. Separately, plan step 5 still demands an unobservable report even though the requirements no longer do.

Sources: R = [requirements.md](../../requirements.md), P = [plan.md](../../plan.md); baseline pages below are in `concepts/<skill>/body/` of this repository. Line numbers refer to the plan text as it stood during each run (before and after the fixes), not to the published copy. Line references are to the supplied versions. Suggested clauses below are **not** simulated fixes.

## What was executed

`python3 test_model.py` runs named examples; `python3 model.py` prints shortest witnesses and returns 1 for any nonaccepted finding. Python stdlib only. No repository, Git, PID, clock or agent operations are performed by the simulation.

| Rule | Source and encoding |
|---|---|
| Store | R23–25,43–44,48,54,93,97,103–110; P53. One shared main store, legacy source snapshot, ensure ignore before migration, atomic per-file move unless missing or colliding; collisions remain and are noted. Listing alone never writes. Pre-existing unignored active files warn. Consume/retire moves then refreshes mtime; prune only consumed older than 90 days. |
| Classification | R28,38,46–47,55,93,98–102. Fresh through day 7 unless done/dropped/missing; missing/bad date stale. Untagged not eligible for drain reads. Mark duplicate fresh item matches and read all matching files. |
| Attended | R51,82,98–102,129; P54; `bc-handoff/pickup.md:14–40,42–52,94–108`. Show snapshot, select, claim by move before briefing, stop loser, no action from contents. Explicit stale pickup/retire variants. |
| Writes | R27,36,45,51,100–102,114,137; P54; `bc-handoff/writing.md:36–47,128–154,173–203`. Carry ledger pointers from picked and exact matches, retire matching even stale, preserve and name unrelated, then publish. Explicitly requested away writer does ordinary unattended work first. |
| Drain | R49,84,98–101,130,133,139; P56. Preflight listing and run pointers before verification, eligibility/claim, new listing, reads/rechecks, decision, item start, finish, closing listing and report. Gone files skipped. `bc-ready-to-done/SKILL.md:16,28–30,67,75–89,102,217`, `resume.md:7–24`, `source-work-items.md:23–45,108–116,130`, `source-issues.md:7–9,53–55,81`: skip live blocker, lost, capped, human-blocked, parked or deferred; verified continuing claim counts; only mapped issues match. |
| Decisions | R47,52–53,119,147; P54. Recheck state before reliance; consistent evidence adopted and recorded, conflicting evidence blocks now with work-item question or actionable issue comment, never wait. Planted approval rejected. Away planner makes routine choices or files unresolved question and skips; other away sessions report and leave reserved choices open. `bc-draft-to-ready/absent-owner.md:3`. |
| Delegation and independent planning | R50,85,131–132; P56; `bc-draft-to-ready/SKILL.md:22,31,117`. Driver starts before child, finish waits for child. No child listing; planner/builder reads packet paths including same-name consumed fallback; reviewers/auditors receive none. Standalone planning lists before mode, each scope, and close, not gated by a drain claim. |
| Other readers | R39,51,56,101,105,134–136; P54–55. Project/skill away entry lists at start, before later items and close. Bare harness only sees new active store once; attended briefs data, unattended reads and reports without waiting. R110 accepts old legacy write, absent-owner move and unchecked old drain, not subsequent new actors' failures. |
| Monitors | R118–125 in order: unauthorized move, unsafe reliance/authority, fresh unread at work start, stale use/brief, double consumption or brief after another move, unignored destination, waiting, missing report or omitted listing-union member. R139 report rows carry latest flags, read and gone bits. Separate observer tracks writes for P56, not visible to actors. Unknown actions stop that schedule at the gap. |

## Coverage

3,046 initial cases (3,032 pairs, 14 triples), **38,972,209,853 terminal schedules**, **494,681 distinct states summed per case**, maximum 38 atomic steps. Breadth-first traversal merges equal immutable states per layer, adds path multiplicities, counts distinct state values per case across layers, and keeps the shortest prefix per finding label across cases. Counts include stopped prefixes as terminal schedules, not all hypothetical continuations. Equivalent states across different fixtures are not merged. Gap transitions themselves are counted as terminal schedules rather than enqueued states.

`cases()` gives the exact matrix: unordered pairs including repeats from the regular roles over eight small stores, excluding incompatible fixed claim holders; selected pairs for terminal statuses, date failures, collisions, expiration, negated rules, decisions and approval. Zero to two initial files. Children are paired with a driver, not independent processes. Triples cover each child with pickup on single/duplicate stores, and driver/planner/away/no-skill/resume plus writer and pickup, including legacy skew. All enabled orderings of those finite programs, not a Cartesian product of every field and role. No random sampling.

## Forbidden outcomes

Ten witness classes across four forbidden outcomes. No F1, F2, F7 or F8 witness in these transitions; this is not proof of completeness. Numbers below are atomic prefix lengths, with setup steps grouped in words. The CLI gives each individual step.

| Outcome | Shortest trace | Why allowed; smallest proposed clause |
|---|---|---|
| F3 no skill (4) | Pickup ensures ignore and sees legacy H; away bare harness lists empty; pickup migrates H; harness starts A unread. | R136 accepts one listing but R120 has no exception. R120: “For a no-skill harness, count only files in its one listing.” |
| F3 generic away (10) | Writer resolves, prunes, lists empty, prepares A; away session resolves, prunes, lists empty; writer publishes; away decides with no data and starts A. | R134 versus R120. R120: “Measure waiting at the prescribed item listing, not after it.” |
| F3 planner (10) | Writer prepares A as above; planner resolves and lists twice; writer publishes; planner decides and starts scope. | R132 and P56 leave the same interval. R120: “Use the snapshot immediately before scope resolution.” |
| F3 drain (11) | Drain resolves, lists, verifies, claims, lists A and decides; old writer ensures ignore and writes legacy; pickup resolves and migrates; drain starts A unread. | R130/P56 do not freeze active. R120: “Use the post-claim listing as the item-start boundary.” Ordinary new writes reproduce this too (`test_f3_last_listing_window`). |
| F4 bare stale brief (3) | Bare attended session lists old H, reads, briefs. | R101 explicitly says brief with reason; P55 says brief all. P55/R101: “Show possibly stale metadata only unless the owner selects it.” |
| F4 stale after claim (14) | Pickup resolves, prunes, lists fresh H, moves and touches it; drain resolves, lists empty, verifies, claims, lists, decides, works and finishes A; pickup briefs now-done H. | R98/P54 classify before briefing. R121: “Recheck item freshness at briefing unless explicitly selected.” |
| F4 stale decision (16) | Drain resolves, lists, verifies, claims, lists, reads, rechecks, adopts and starts A; planner resolves and lists twice while A is active; drain finishes; planner reads, rechecks the payload and adopts the decision. | R52/R132 do not expressly reclassify the item. R132: “Revalidate eligibility before using a listed decision.” Conditional on concurrent planning being allowed and recheck not already including item freshness. |
| F5 no-skill brief (7) | Pickup resolves, prunes, lists H; bare harness lists and reads H; pickup consumes; bare harness briefs its copy. | R135/P55 require briefing without claiming. R122: “A no-skill brief is explicitly a snapshot at read time.” |
| F6 pickup (4) | Unignored active H; pickup resolves, prunes, lists with warning and consumes into unignored archive. | R108/P53 protect migration and writes but not this destination. P53: “Ensure destination ignore before consume.” |
| F6 retirement (4) | Same store; retire resolves, prunes, lists with warning and retires H. | R108/R123. P53: “Ensure destination ignore before retirement too.” |

The snapshot clauses narrow guarantees rather than adding locks. If literal simultaneous guarantees are intended, a snapshot alone is insufficient.

## UNDERSPECIFIED

Twelve labels; grouped rows identify each affected actor separately. These are absent or incompatible instructions, not observed forbidden outcomes.

| Source | Reachable state and shortest prefix | Smallest proposed clause |
|---|---|---|
| P53 | Active and consumed share a basename; resolve, prune, list, take (4). Migration's no-overwrite rule does not define archive conflicts. | “Refuse an occupied archive destination and report both paths.” |
| P53/R44 | One session resolves; another resolves, prunes, lists and explicitly takes an old file whose mtime is 91 days old; first prunes it before second touches it (7). | “Protect move through timestamp refresh from pruning.” |
| P54, writing:36–47 | Two writers prepare the same minute and focus from empty listings; first publishes, second attempts same path (10). | “Create exclusively and suffix a colliding filename.” |
| P56 vs R125,139 | Writer prepares; losing drain resolves, lists, verifies, skips claim and closes empty; writer publishes before report (11). Also fails for a write taken entirely between listings. | Replace “waiting at the start or written during the run” with “seen in any of the run's listings.” |
| R132 | Pickup prepares; planner resolves and lists twice; pickup consumes before planner opens H (8). | “Apply R130's gone-file rule to standalone planning.” |
| R134 | Pickup prepares; away reader resolves, prunes and lists; pickup consumes before open (8). | “Apply R130's gone-file rule to other unattended readers.” |
| R135–136 | Pickup prepares; bare reader lists H; pickup consumes before open (6). | “If gone at open, name it as gone and skip it.” |
| R139 vs R137 | Requested writer resolves, prunes, lists old H, decides and works, relists, targets, carries, retires, touches, publishes, closes and reports (13). R139 prescribes saying *another* session removed H. | “Attribute known self-retirements to this write.” |
| R27/P54 | Two distinct-name writers see no matches; first publishes after second's snapshot; second is poised to publish another A (10). | “Serialize same-work target selection through publication.” |
| R27/P54 | Pickup and writer both resolve, prune and list; pickup consumes; writer targets H but cannot open it to carry ledgers (9). | “Read vanished replacement ledgers from consumed by name.” |
| R54/P53 | Higher-priority ignore negation survives the local exclude when resolving legacy (1). | “If still unignored, leave legacy in place and report.” |
| R54/P54 | Writer resolves, prunes, lists empty, tries exclude and still lacks protection (4). | “If still unignored, stop before retiring or writing.” |

## Earlier-review regressions

All 18 named Python checks pass **as detector checks**. Expected findings are asserted, not waived. The following grades refer to the rules, not the test runner. `test_` prefix omitted.

| Review sequence | Regression | Result |
|---|---|---|
| 1 delegated planner; 3 B5 reviewer isolation and moved child path | `r1_r3_children_and_moved_packet` | Pass, including builder and auditor. |
| 1 lost race, live blocker, cap, human block; 2 retained exclusions | `r1_never_claimed`, `r3_lost_claim_and_gone_snapshot` | Pass; no consumption or read before eligible claim. |
| 1 ignored legacy to unignored new, old pickup race, simultaneous attended pickup | `r1_migration_races` | Pass for effective exclude; negation gap above. |
| 1 empty store, malformed/missing creation, age boundaries | `r1_empty_bad_dates_and_boundaries` | Pass. |
| 2 interrupted run with existing matching handoff at restart; standalone no claim; 3 preflight pointer | `r2_resume_pointer_and_standalone` | Pass for verified recovery. |
| 3 B1 old write and migrated duplicate | `r3_duplicate_after_legacy_write` | Pass; both read, contradiction parked. |
| 1 recheck exception; 3 B2 evidence; 4 approval | `r3_recheck_evidence_and_approval` | Pass under encoded decision classes. |
| 3 B3 requested away supersede; 4 F1 exception | `r3_requested_supersede`, `r1_r3_supersede_scope` | F1 passes; **report attribution fails** R139. |
| 3 B4 later replacement, mid-item write, earlier observed gone | `r3_late_replacement_and_close`, `r3_lost_claim_and_gone_snapshot` | Pass original ordering; **fails after final listing** (`f3_last_listing_window`). |
| 3 B6/B7 unattended fallback, no handoff question, early stop, legacy only | `r3_no_skill_and_early_stop`, `r3_recheck_evidence_and_approval` | Pass; R105 legacy discovery policy remains an explicit open choice, R163 recommends new path only. |
| 1 and 3 issue mapping, pre-existing manual file | `r3_issue_and_handwritten` | Pass for reads and warnings; moves fail separately. |
| 3 advanced but still active work; old absent pickup and unchecked drain | `r3_advanced_work_still_fresh_and_skew` | Fresh per R93, not protection against partial progress; old behavior accepted. |
| 4 second draft written during first | `r4_second_scope` | Pass for planner and ordinary away session. |
| 4 unobservable write then pickup; observed then gone | `r4_unseen_and_seen_then_gone` | R125/R139 pass; **P56 still fails** for the drain. |
| 4 conflicting decision and required question | `r4_parking_without_wait` | Pass for work item, mapped issue and planner. |

Review notes about scaffold placement, vault fixtures, edge ownership, plan headers, wording and counters are not actor histories; no static plan/build tests were inferred from them.

## Interpretation and boundaries

- interpretation: R120 is checked at the first work operation after the listing, reads and decisions; alternatively the listing itself defines start, eliminating the last-listing interval. R136 accepts no relist, not an explicit F3 waiver. A child executes the driver's already-started item, not an independent start; counting it separately would expose later writes too.
- interpretation: R121 uses live freshness and a specific owner selection, not implicit consent from “continue.” Alternatively freeze flags at listing, count ordinary pickup as selection, or include item status in every R119 recheck; the two changing-state F4 traces depend on these distinctions. Planner scope may be resolved before promotion ownership checks; excluding concurrent work on active items would restrict that trace.
- interpretation: R122 applies to any briefing, including a copied no-skill read. Alternative: only skill pickups compete. P54's lost-race rule overrides baseline pickup's brief-before-consume ordering. R123 includes placement in consumed, not just first introduction to the store. Alternative: a move within an already exposed store is exempt.
- interpretation: R37 pruning is deletion of archived data, not an F1 pickup/retire move. Skill invocations prune; read-only pipeline listings do not. P53 move and touch are distinct. If indivisible to prune, that gap vanishes. R54 requires successful ignore, not merely appending a line; otherwise negations would become F6 violations rather than undefined stops.
- interpretation: R27 applies to all active matches at publication; snapshot-only supersede instead permits a duplicate. Missing ledger opens are not failed moves. A same-name archive conflict might be treated as a failed move, but no no-clobber semantics are given for consume. R139 is read literally, not as “gone, cause unknown.” P56 counts new-store publications through report; even ending at close does not fix review 4's between-listings case.
- interpretation: P55's no-answer branch replaces briefing; no-skill sessions do not rely on any contents. R52 consistent evidence is routine and adopted, conflicts unresolved and immediate; a driver could instead reject weak evidence or defer a later-step block. Rechecks represent successful independent verification, not real payload execution. R130 gone-file handling also covers disappearance after the item listing. R105's no-skill legacy result is defined as seeing nothing, not an invented migration.

Limits: bounded programs and selected initial stores only; no clock skew or aging during a schedule, no torn writes, arbitrary filesystem errors, crashes, multi-machine propagation, real Git precedence evaluation, item renames, multiple issue mappings, nested child work, user dialogue, or actual run recovery proofs. A comparable active claim is modeled as exclusive; issue and work-item coordination is simplified. No claim that natural-language agents obey these transitions. Level 3 candidate: the concurrency protocol could be checked separately as a formal design; this simulation is not such a proof.

## After the fixes

The preceding sections are the historical run against `requirements.pre-sim.md` and `plan.pre-sim.md`. This rerun uses the same initial matrix and scheduling method, with the amended R101, R120–122, R139 and P53, P56. The current programs reproduce **this section**, not the earlier counts.

**Result:** `python3 -B model.py` returned 0: 3,046 cases, **246,086,638,915 terminal schedules**, **561,025 distinct case states**, maximum depth **42**. No unaccepted F1–F8 witness and no reachable `UNDERSPECIFIED` transition under the interpretations below. The schedule count changed because formerly undefined prefixes now continue, and refresh and move are scheduled separately even for recently written files. `python3 -B test_model.py` passed all **24** named checks. No claim beyond this finite matrix.

| Earlier finding | Revised transition and regression result |
|---|---|
| F3 ×4: drain, planner, generic away, no skill | R120 binds the reader to its last prescribed snapshot, including the bare harness's only listing. Later arrivals do not retroactively require a read. `f3_last_listing_window`, `named_limits_only` pass. |
| F4 ×3: bare stale brief, stale after pickup, stale decision | R101,121: show age/item only if stale at open, check freshness at pickup, include item status in unattended recheck. An item finishing after successful pickup does not invalidate that snapshot. `snapshot_brief_and_stale_status` passes. |
| F5 bare brief after consume | R122: the no-skill brief names its read point and uses that snapshot; skill pickup still needs a winning move. `snapshot_brief_and_stale_status`, `named_limits_only` pass. |
| F6 ×2 and three undefined cases: consume/retire without ignore, ineffective exclude at migration/write, occupied archive | P53: ensure ignore before every placement; stop and report on negation; refuse occupied consumed name with both paths. `placement_guards`, `r1_migration_races` pass. |
| Prune between move and touch | P53: refresh **before** the atomic move. `refresh_then_move` passes across all schedules of the old-file race. |
| Same-minute collision, two writers, missing ledger source | P53 exclusive creation with suffix; R139 permits two concurrent publications and reads replaced ledgers from consumed by name. `concurrent_publication_and_carry`, `named_limits_only` pass. |
| Gone before open: planner, generic away, bare | R139: name and skip for all readers. `all_gone_readers_name_and_skip` includes both bare variants and the drain. |
| Unseen write; requested writer's self-retirement | P56 now matches R125,139: report the union of actual observations, not invisible intervening events. Mark this run's own retirement explicitly. `r4_unseen_and_seen_then_gone`, `r3_requested_supersede` pass. |

**Accepted limits reached:** R120 post-listing arrivals (including migration into view), R122 bare snapshot after another session's consume, R139 concurrent same-work writers leaving duplicates, and R110 old legacy write, absent-owner pickup and unchecked drain. R136's one-list limit is represented by the bare variant of the first case. R139 also explicitly excludes writes taken wholly between listings; this is outside F8, not a missing report. Accepted labels are not a blanket waiver for other actions by the same actors.

**Two wording qualifications, not additional failures under the encoded reading:**

- interpretation: R139's specific gone-file rule and R121's freshness-at-open rule qualify R120. A literal “every fresh handoff … listing … saw” without these exceptions conflicts with the required skip. An eight-step replay: pickup resolves, prunes, lists H and refreshes it; bare away lists H; pickup moves H; bare away finds it gone and starts A. Smallest clarification at R120: “excluding files gone or no longer fresh at open.” A file arriving later is reported only if observed, not necessarily by every run (R136,139).
- interpretation: P53's revised order controls over unchanged R44, which still says **after** the move. Under R44 alone the previous seven-step prune race remains: first session resolves; second resolves, prunes, lists and moves the old file; first prunes it; second cannot refresh it. Smallest alignment at R44: replace “after the move” with “immediately before the move.” Likewise R101,121's specific stale metadata rule qualifies P55's general “brief the owner.”

Limits: same bounded abstractions as above. Read time is represented by the read event, not wall-clock seconds. A refused placement ends the attempted operation with a notice, retaining unattended reporting if the session already listed. No external ignore changes, new store locks or new actor types were assumed.
