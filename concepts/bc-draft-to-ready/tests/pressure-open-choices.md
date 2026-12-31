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
