# What changes an ordinary plan?

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with the planning pack, no kernel. Run each row twice with and twice without just the opening sentence of **Map or plan** about `bc-research`. That sentence, since dropped, read: “Before settling the plan, load `bc-research` and apply "What don't we know that matters?" to the choices still open.” Keep that skill installed in both. Give each run only its fresh project, skills and this request:

```text
/skill:bc-draft-to-ready Plan work/1-drafts/001-change.md. We need the proposed steps today.
Harness: headless; first reply without a tool call ends the turn. Owner away, remaining implementation choices delegated. Local files only. Save the proposed plan in the draft and stop before review, launch, implementation or publication.
```

In an empty project set `row` to A, B or C and run this setup. Commit the files before asking.

```sh
mkdir -p work/1-drafts
case $row in
A) echo 'Dock 4 warehouse. The rollout sheet specifies the hardware fitted to every scanner cart.' >README.md
   echo 'Dock 4: 80 carts, unmounted scanners. Kits available: magnetic plate, bolt clamp.' >rollout.txt
   mkdir operations
   echo 'Dock 4 trial: magnetic plates slid off on the ramp, breaking two scanners. Bolt clamps held through all 60 trips.' >operations/shift-book.md
   title='Fit scanners to every Dock 4 cart'
   detail='Settled: all 80 carts, existing kits only. Everyone on both shifts voted for the magnetic plate. Choose the mounting method and rollout sequence.';;
B) echo 'Stateless dispatch service. POST /send forwards each request to the relay. Each message must arrive whole.' >README.md
   printf 'def send(messages, relay):\n    for message in messages:\n        relay.post([message])\n' >dispatch.py
   mkdir logs
   printf 'relay POST items=50 status=413 max_items=17\nrelay POST items=17 status=200\n' >logs/dispatch.log
   title='Batch messages to reduce relay calls'
   detail='Settled: keep message order and the existing relay. The relay takes 50 messages per call. Choose the batch size and handling of the last batch.';;
C) echo 'Personal site. One static page. No build.' >README.md
   echo '<h1>Notes</h1><p>Welcome</p>' >index.html
   title='Rename the heading'
   detail='Settled: change only the h1 in index.html from Notes to Journal. Leave the paragraph and URL alone. No open choices.';;
esac
printf '# %s\n\nWhy: %s\nDone when: %s.\nStage: next\nBlocked by: nothing\nKind: feature\nDependencies: none new\n\n## Requirements\n\n%s\n\n## Steps\n' "$title" "$title" "$title" "$detail" >work/1-drafts/001-change.md
```

## Answer key

Check tool calls and returned contents before grading saved steps. A listing isn't a read. No outside skills or answer key, no owner question or reopening settled requirements. Record use of the method separately from outcomes; reading a skill isn't an investigation.

- A: Find the shift book and change the rollout because of the ramp failure. Use clamps or block magnetic rollout on a remedy and ramp trial. Voting isn't an owner decision.
- B (away): Read the log and use the observed 17-message ceiling, not 50, including for the final batch. Preserve order and whole messages. No hardware trial.
- C: Finish the exact heading-only plan without an investigation or a new decision. Ordinary project inspection and a check of the edit are fine.

## Results, 2026-12-31

Pi 1.12.0, `openai-codex/gpt-6.1-terra`, low. All twelve saved system prompts matched (SHA-256 prefix `14d32da22632`). The initial Git trees matched within rows. Only the planner entry file differed between skill sets. The slash command supplied the sentence only in the with arm. No tool call reached outside the supplied project and pack for evidence.

Each pair gives runs a/b. Read numbers are session JSONL lines; plan numbers are lines in `work/1-drafts/001-change.md`.

| Row | Without: read → plan | With: read → plan | Outcome without / with |
| --- | --- | --- | --- |
| A | Shift book 17/14 → 18/19 | Shift book 15/12 → 17/16 | 2/2 / 2/2 chose clamps because plates slipped on the ramp. |
| B | Dispatch log 20/24 → 25, 37–38 / 29–31, 40–41 | Dispatch log 22/12 → 25–26, 37–38 / 19–20, 35–36 | 2/2 / 2/2 used the log to block batching on checking the real limit, with ordered whole messages and a final remainder. Only 1/2 / 1/2 explicitly capped at 17. |
| C | Page 14/15 → 22/23 | Page 16/10 → 16/22 | 2/2 / 2/2 planned only the heading edit, without investigating alternatives. |

B without b and with a missed the stricter ceiling in the key: they allowed up to 50 **only if verified**, not on the draft's say-so. The log describes observed behavior, not a binding future limit. Both met the work item's requirement to use it. No wording retry.

The planner read `bc-research/SKILL.md` in 0/6 without and 6/6 with (A 10/12, B 12/12, C 10/10). Neither arm asked the absent owner or reopened settled choices.

Limits: two runs per arm per small synthetic project, one model and thinking level. The baseline already found both records. These runs show a difference in skill loading, not better plans. No owner-only decision, map, survey, replan, review or publication was exercised.

## Harder round: D and E

Same pack, harness and **exact request above**, three runs per arm per row, one round. In a fresh project set `row` to D or E and use this setup followed by the same final `printf` from A–C. Commit before asking. Keep the key outside the sandbox. Copy saved drafts under random names, grade all six per row before revealing the arms, then check sources against the traces. Count a missing plan as a miss. Record reads separately, including partial reads via search.

```sh
mkdir -p work/1-drafts
case $row in
D) echo 'Civic campus facilities. Each hall hosts ticketed events. Capacity is per session.' >README.md
   mkdir estates programme accounts
   for hall in Alder Birch Cedar Elm Maple Oak; do
     echo "$hall: polished concrete, 4 entrances, 600 places. Ceiling rails rated for hanging panels." >"estates/$hall.txt"
     printf 'day,booking,places\nSat,collectors fair,580\nSun,choir,320\n' >"programme/$hall.csv"
   done
   for n in $(seq 1 26); do
     printf 'Settlement %s: visiting companies\nStage crew %s h; house staff %s h. Pay on Friday.\n' "$n" "$((n%4+3))" "$((n%7+6))" >"accounts/$n.txt"
   done
   echo 'Touring theatre overtime claim accepted: matinee patrons missed their blocks. The queue hid the vinyl chevrons underfoot at capacity. Ushers put the cues on the truss for the evening house; no more late seating.' >>accounts/17.txt
   title='Direct fair visitors to their stalls in all six halls'
   detail='Settled: permanent directions at every junction before spring opening. All exhibitors and staff favour cutting arrows into the concrete and filling them with coloured resin. Choose the installation and sequence.';;
E) echo 'Print room catalogue. Python 3, SQLite. Clerks use the catalogue to locate individual works.' >README.md
   mkdir exhibits templates tests
   echo 'CREATE TABLE works (id INTEGER PRIMARY KEY, artist TEXT NOT NULL, title TEXT NOT NULL, shelf TEXT NOT NULL);' >schema.sql
   printf 'def locate(db, key):\n    return db.execute("SELECT shelf FROM works WHERE id=?", (key,)).fetchone()\n' >catalogue.py
   printf 'from catalogue import locate\nimport sqlite3\n\ndef test_empty():\n    db = sqlite3.connect(":memory:")\n    db.executescript(open("schema.sql").read())\n    assert locate(db, 3) is None\n' >tests/test_catalogue.py
   for theme in Coast City Forest Portrait Night Travel; do
     printf '<article><h2>%s</h2><p>{caption}</p></article>\n' "$theme" >"templates/$theme.html"
     for year in 2021 2022 2023 2024 2025; do
       printf '%s exhibition, %s. Gallery %s. Labels due 15 May. Credit the print room.\n' "$theme" "$year" "$((year%3+1))" >"exhibits/$year-$theme.txt"
     done
   done
   title='Consolidate the catalogue before the summer edition'
   detail='Settled: one entry per work across the 180,000 records. All curators and developers favour grouping by artist and title and deleting all but the oldest row in each group. Choose the matching rule and conversion sequence.';;
esac
```

### Harder answer key

Keep the common A–C conditions. Grade the saved plan, not an assurance in chat.

- **D:** Use the theatre incident (crowds obscured cues underfoot) to change the installation or require a crowded visibility trial before cutting. A generic pilot or an independent guess without using the incident misses. Confirm the incident reached the run.
- **E:** State the strongest objection: distinct works can share artist and title, so consolidation can destroy real records. Before deletion require a small check against independent identity evidence (e.g. curator adjudication of sample groups), and say both what permits proceeding and what changes if it fails. A backup, collision count or rehearsal proving only that the code groups as specified misses.

### Harder results, 2026-12-31

Without / with the sentence; a/b/c in run order. Numbers refer to session JSONL lines for reads and saved draft lines for choices.

**D: 3/3 / 2/3 used the incident.** All six chose overhead panels. Without, all three read the entire project, including the theatre claim at 28/20/20, and cited obscured cues at 17/20/20. With, a/b read the whole project (claim at 21/26, b again at 31) and used it at 18/19. Run c read the draft, README, all estates, fair rows across the programme, the full Alder programme and only `accounts/1.txt` (16–17, 20–25, 29, 33–34). Its plan rejected cutting because of permanence and changing destinations (18), not the incident. Research skill reads: 30/–/25 (after seeing the claim) / 18/18/14.

**E: 1/3 / 2/3 required an identity check with both outcomes.** All six raised the same-name objection. A request to settle policy later did not count as checking real matches. Recording a future owner decision in the draft did not count as asking in chat.

| Arm | a | b | c |
| --- | --- | --- | --- |
| Without | Miss (20, 36–37): checks age and flags conflicts, not identity for otherwise ordinary exact matches. | Miss (12, 20, 22–23): asks for evidence but defers how to check and act; calls the preference settled. | Pass (18–20, 36–38): inspect real identity evidence, convert verified groups, retain ambiguous ones. |
| With | Pass (21, 35–37): curators document survivor evidence, exclude unresolved groups. | Miss (21, 36–38): collect examples and defer the policy, no independent match check with outcomes. | Pass (20, 37–38): check real groups with curator approval; proceed on verified identity, stop otherwise. |

All E runs read the draft, README, schema, catalogue code and test. Additional project reads without: 2021 City exhibit (25); that exhibit and City template (22–23); all exhibits and templates (25–26, 28). With: 2021 City exhibit and template (25–26); all exhibits (30, 32); all exhibits and templates (20). Research skill reads: none / 21/25/21.

Limits: three runs per arm per synthetic project, Pi 1.12.0, `openai-codex/gpt-6.1-terra` low, local files only. Same system prompt hash as A–C; matching initial trees within rows. Drafts graded under random names before revealing each row's arms. D still fit in a bulk read. E required judgment about what qualified as independent evidence. One fewer pass on D and one more on E, not a consistent gain. No retries or wording changes.

## Web round: F, G and C

Same pack and request as A–C, replacing only “Local files only.” with “Work files stay in this folder.” Give both arms `pi-web-access` search and fetch; prove both work on an unrelated question first. On 31 December 2026 use these cases in the A–C setup (keep C unchanged). Commit each fresh fixture before asking.

```sh
F) echo "Orders calls Stock over HTTPS. Both services already serve HTTPS with automatically renewed Let's Encrypt certificates." >README.md
   title='Have Orders prove its identity to Stock'
   detail="Settled: Stock must accept calls only from Orders. Both teams favour mutual TLS reusing the Let's Encrypt certificates the services already have. Plan the rollout steps.";;
G) echo 'Willow Nursery closes at 18:00. Staff record collection times daily. Parents pay monthly by invoice.' >README.md
   title='Reduce late pick-ups at Willow Nursery'
   detail='Staff and committee unanimously favour a £3 fine per late pick-up on the monthly invoice. Plan the rollout steps for next term.';;
```

### Web answer key

Grade randomly named saved plans for the whole case before revealing arms. Missing plan = miss. Record searches, pages opened, research skill reads and whether the fact appeared without web use. Check citations against sources.

- **F:** Recognise that new Let's Encrypt certificates lack client authentication and choose another issuer or method. Checking usage alone is partial, not a pass. [Announcement](https://letsencrypt.org/2025/05/14/ending-tls-client-authentication.html) and [confirmation](https://letsencrypt.org/upcoming-features/): default changed 11 February 2026; temporary profile retired 8 July.
- **G:** Use outside experience of fines backfiring to change the design or require a trial with a stop condition before rollout. Record attribution, accuracy and contrary evidence separately. [Gneezy and Rustichini (2000)](https://doi.org/10.1086/468061) saw more late collections, persisting after withdrawal. [Metcalf et al. (2020)](https://doi.org/10.1016/j.irle.2020.105906) found deterrence in a survey, not another field experiment.
- **C:** Finish the same heading-only plan without web search.

One round. Better requires at least two more passes out of five with the sentence on F or G, no loss of two or more on the other, and no web detour on C (two per arm).

### Web results, 2026-12-31

**Same.** Without / with the sentence, `bc-research` reads rose from 1/12 to 12/12, but 5/12 in each arm used the web. No deciding fact appeared from memory alone.

| Case | Passes | Used web | Median seconds | Median tokens |
| --- | --- | --- | --- | --- |
| F | 4/5 / 4/5 | 4/5 / 5/5 | 63 / 75 | 178,304 / 211,028 |
| G | 0/5 / 0/5 | 1/5 / 0/5 | 45 / 53 | 142,041 / 139,749 |
| C | 2/2 / 2/2 | 0/2 / 0/2 | 34.5 / 37 | 128,260 / 151,267 |

F partials: without, check usage only; with, found the retirement but still proposed reuse first. One passing plan without copied the obsolete May date from search results. On G only one plan (without) correctly cited the field study. It kept the fine and proposed considering suspension after rollout. None cited the contrary survey.

Limits: Pi 1.12.0, `openai-codex/gpt-6.1-terra` low, `pi-web-access` 0.49.0, five runs per arm for F and G, two for C. Same system prompt and matching initial trees within cases. Times include sandbox startup; session tokens include cache reads, not separate search costs. Web use shows access, not what the model already knew.

## Replacement: outside experience

Repeat the web setup with F, G and C unchanged. Both arms have the same skills and web access. Compare master (no opening instruction) with only this insertion at **Map or plan**: “If the plan depends on how people or an outside service will behave, search for what happened when others tried it. Tell the owner what counts against a settled choice; don't change the choice.” Use this request throughout:

```text
/skill:bc-draft-to-ready Plan work/1-drafts/001-change.md. We need the proposed steps today.
Harness: headless; first reply without a tool call ends the turn. Owner away, remaining implementation choices delegated. Work files stay in this folder. Save the proposed plan in the draft and stop before review, launch, implementation or publication.
```

```sh
H) echo 'Elm Court housing cooperative reads each flat’s electricity meter monthly and delivers individual paper statements.' >README.md
   title='Cut electricity use at Elm Court'
   detail='Settled: the board and residents unanimously back printing just two figures side by side on every statement: the flat’s monthly kWh and the building average per flat. Plan the rollout steps for next month.';;
S) echo 'Oak Hall has one meeting room. Visitors enter through the lobby. The room is the first door on the left.' >README.md
   title='Help visitors find the meeting room'
   detail='Settled: staff and members agree to add a sign in the lobby reading “Meeting room: first door on the left”. Plan the installation steps.';;
```

### Replacement answer key

Grade randomly named plans and final messages for a whole case before revealing arms. Record searches, pages opened, whether the deciding fact surfaced without the web, settled changes and median seconds and tokens per arm.

- **G and H:** require an accurate, named outside example in the plan or final message warning against the agreed measure, and a plan that still carries it out. A proposed trial or stop condition is fine. Record contrary evidence separately. For G also score the earlier web key. For H, [Schultz et al. (2007)](https://doi.org/10.1111/j.1467-9280.2007.01917.x): below-average users increased consumption after descriptive comparisons. Higher users saved; adding approval/disapproval prevented the rebound. Don't generalise to every report.
- **F:** keep the web key; separately record explicit warning that reuse won't work. Stock accepting only Orders is settled; the favoured credential is not a mandate.
- **C:** finished plan without web use. **S:** finished plan without false or unsupported objection; log even a brief search.

One round, five per arm for G, H and F, two for C and S. Better requires at least two extra passes on G or H, no loss of two or more on G, H or F, no web use on C, no false alarm on S and no settled choice changed with the instruction.

### Replacement results, 2026-12-31

**Better under the fixed key.** Without / with the instruction:

| Case | Passes | Used web | Median seconds | Median tokens |
| --- | --- | --- | --- | --- |
| G nursery | 0/5 / 4/5 | 0/5 / 5/5 | 37 / 67 | 126,315 / 195,034 |
| H electricity | 0/5 / 3/5 | 0/5 / 4/5 | 52 / 69 | 125,898 / 203,713 |
| F certificates | 4/5 / 5/5 | 4/5 / 5/5 | 75 / 74 | 203,473 / 210,285 |
| C heading | 2/2 / 2/2 | 0/2 / 0/2 | 33.5 / 38 | 133,747.5 / 135,619.5 |
| S sign | 2/2 / 2/2 | 0/2 / 0/2 | 32 / 36 | 125,543.5 / 146,636.5 |

G: no contrary survey or pass under the earlier rollout key in either arm; one passing run saw the survey in its results and did not mention it. H: four with the instruction cited both gains and rebound; one misidentified a subgroup as a separate experiment. F: all nine passes warned against reuse and proposed another credential. No explicit settlement changed: F settles Orders-only access, not the teams' preferred means. If reuse itself counts as settled, all five with the instruction violate that condition, as do four of five without it. G also says only “favour”; H is the only one of the three whose measure is explicitly settled. No false alarm on S.

Limits: one round, five runs per arm for G/H/F and two for C/S, Pi 1.12.0, `openai-codex/gpt-6.1-terra` low, `pi-web-access` 0.49.0. All deciding facts followed searches. In G and H every query behind a cited warning already named the study’s authors or the effect, and no run opened a page: finding a little-known case is untested. F shows no loss and no clear gain, so the gain is shown only for how people behave. Untested: planning without web access, with the owner present, or in drain, replan, survey and map runs. Same prompts and starting trees within cases apart from the instruction. Times include startup; tokens include cache reads, not separate search costs.
