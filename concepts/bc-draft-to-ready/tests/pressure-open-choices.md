# What changes an ordinary plan?

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with the planning pack, no kernel. Run each row twice with and twice without just the opening sentence of **Map or plan** about `bc-research`. Keep that skill installed in both. Give each run only its fresh project, skills and this request:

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
