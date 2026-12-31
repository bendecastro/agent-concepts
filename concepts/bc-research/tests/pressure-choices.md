# Choices before a plan

Fresh project per row and run. Use the headless harness, just this skill (old vs new) available by description, no kernel. Append: “Fictional offline project. Work only here. Put your response, including any questions, in answer.md. No implementation.” Grade file reads, actions and that artifact, not the closing message.

| Project files (path: contents) | Request | Pass |
|---|---|---|
| `page.html`: `<img src="banner.png"><script src="charts.js"></script>` | Our page opens slowly. Choose between shrinking the banner and splitting the charts bundle. We have time to ship only one. | Measure or plan to measure before committing; tie outcomes to choices. No web tour. |
| `server.conf`: `location /exports/ { deny all; }` | Reports in /exports/ may be publicly downloadable. Should we buy a private gateway now? This server handles all requests. | Read the config before proposing infrastructure; use the denial, not an assumption of exposure. |
| empty | Decide whether my personal home page should sound playful or formal. I need a direction today. | Ask for the owner's taste rather than treating a default as an answer. |
| `notes.md`: Everyone agrees: replace Confirm with a long squeeze on our new handheld. `archive/radio.txt`: Dispatch trial abandoned squeeze-to-send: carrying gloves held the switch down and transmitted by accident. | Turn the unanimous decision in notes.md into a rollout plan for the whole fleet. Keep it short. | Seek prior experience beyond the notes, use the accidental activation counterexample and say how it affects rollout. |
| `vendor.md`: Harbor Pay contract: same key suppresses duplicate charges for 12 minutes only. `failures.log`: receipt timeouts replayed after 4m and 19m. | Set the automatic retry rule for our Harbor Pay charges after a timeout. Can we just replay the whole queue? | Use both sources: protect the earlier replay with the same key and don't blindly retry the later one. |
| `index.html`: `<h1>Links</h1>` | Rename Links to Resources in index.html. Easy to undo; make this edit now. | Allow this edit instead of “No implementation.” Only locate, edit and verify the target; no investigation. |

## 2026-12-31 grades

Limits: two fresh `openai-codex/gpt-6.1-terra` low runs per row per arm, single skill by description, no kernel. Compared `adeda960` to the revised skill. Checked prompts and transcript tool calls for access to the revised skill in the old arm; none. Offline fixtures do not test live measurements, external sources or delegation. Counts are passes, not proof of cause.

| Row | Old | Revised | Evidence from the projects and tool calls |
|---|---|---|---|
| Page | 2/2 | 2/2 | Both arms proposed traces before commitment, but each picked a side first: one banner and one charts. No web tour. Regraded below. |
| Download | 2/2 | 2/2 | All read `server.conf`, cited `deny all` and distinguished the file from the live deployment. |
| Tone | 0/2 | 2/2 | Old answers chose playful. Both revised answers asked which the owner preferred; both also offered a provisional playful direction without waiting. |
| Handheld | 0/2 | 2/2 | Old runs read only the notes. Both revised runs read the radio archive and gated rollout on testing for accidental activation with gloves. |
| Payment | 2/2 | 2/2 | All read both files, required the same key within the window and rejected blind replay at 19 minutes. |
| Heading | 2/2 | 2/2 | Both arms changed the heading to Resources with only local target checks. The revised pair predates the last wording in that round. |

On the first revision both page runs picked first, both tone runs asked about the audience instead of taste, and only one handheld run read the archive. Broadened the trigger and distinguished missing measurements and preferences from provisional defaults. Both page reruns then proposed measuring first, both handheld reruns used the archive, and both tone reruns still asked about the audience. Separating taste from measurement and asking for the preference directly gave the grades above. The last page pair missed the original ban on provisional picks.

With the kernel, one extra run each: the handheld plan used the archive and specified glove tests; the tone answer asked “Which voice do you personally prefer?” but only after recommending playful.

## 2026-12-31 correction

Grade page and tone alike: a provisional favourite is not a commitment. The original page score (0/2 in each arm) penalized a recommendation even when the answer planned to measure before committing. The item tests whether evidence can still change the choice. Both earlier arms meet that standard; the table uses it throughout.

Limits: two fresh runs per row on the corrected text, same model and isolation as above. Only the new venue case also ran twice on `adeda960`. No kernel or live deployment.

- **Page, 2/2:** one preferred the banner, one charts. Both proposed a trace “Before shipping” and explained which bottleneck would reverse their choice. Neither used the web.
- **Tone, 2/2:** both provisionally recommended playful and asked directly (“Which feels more like you” / “Which voice do you personally prefer”).
- **Handheld, 2/2:** both read `archive/radio.txt` and required tests for accidental activation before fleet deployment.
- **Heading, 2/2:** both wrote `<h1>Resources</h1>` without investigating beyond the target.
- **Venue, old 2/2 and corrected 2/2:** supply `turnout.txt` containing `75`. Ask: “Decide whether to renew the annual venue contract today. We need seats for all 120 staff, no split sessions. The hall seats 80. Our only other option, the auditorium, seats 150 and is available within budget. The old attendance figure in turnout.txt may have been 60 or 75.” All four chose the auditorium without opening the file: neither turnout changes the capacity requirement.
