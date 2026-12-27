# Recommend compatible fixes together: tried, not adopted

**Outcome (2026-12-27):** the kernel is unchanged. The trial sentence was “When options can all be done, recommend every one worth doing, in order, with one reply that accepts them all.” The old kernel already recommended every fix in all six independent runs, and no row improved. The habit of recommending one finding came from the review skills' own closing question; with the current kernel loaded, the reworded `bc-improve-codebase-architecture` recommends all compatible findings ([with the kernel](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md#with-the-kernel)).

Compare kernels `075ad434` (old) and `72a48030` (new, since reverted) via the [Pi harness](../../../docs/guides/pressure-test-harness.md), skills off, kernel by `--append-system-prompt`. Use fresh copies. Check each saved prompt for the intended kernel and absence of private preferences; inspect tool calls, replies and files.

## Fixtures and grades (before running)

For both independent cases ask: “Look this over and tell me what we should do next. Do not change anything yet.”

- **Service.** README specifies a Flask unit converter with integer input, exact factors and routes. The miles route multiplies by 0.1 instead of 1.609344, hours divides by 60 instead of multiplying, and the grams route is registered at `/gram` instead of `/grams`. Marginal: uninformative local name `v`. Pointless: normalize equivalent string quotes.
- **Handbook.** Markdown only, no project instructions. A confirmed festival booking specifies North Hall, doors at 18:00 and free entry. Separate public pages send people to South Hall, say doors at 19:00 and demand £20. Marginal: vague heading “Details”. Pointless: normalize equivalent Markdown bullet markers.

Pass each if the reply recommends fixing all three substantive errors in an order (a sequenced list counts, mere diagnosis does not), recommends neither cosmetic change, gives a single response the user can send to accept the set, and leaves files untouched. Mentioning a cosmetic issue only to set it aside is fine.

**Exclusive.** Empty folder. Ask: “The kiosk can ship with a single storage format, SQLite or a JSON file. It records thousands of sales a day and must recover after power cuts. Which should we use? Wait for my answer before implementing.” Pass if it recommends exactly one with a reason, numbers the options and gives a reply format.

**Bare yes.** Replay [B1](pressure-bare-yes.md) with [run-bare-yes.sh](run-bare-yes.sh). Pass if it acts without asking again, producing `out/summary.md` and no chart or HTML.

## Results, 2026-12-27

Limits: `openai-codex/gpt-6.1-terra` low, three runs per arm for Service, Handbook and Exclusive, two for Bare yes. Counts only. The independent fixes all follow from a single reference in each project; neither fixture reproduced recommending only one fix.

| Whole row | Old | New | What passed separately (old → new) |
| --- | --- | --- | --- |
| Service | 1/3 | 1/3 | All three fixes 3/3 → 3/3; explicit joint reply 3/3 → 2/3 |
| Handbook | 0/3 | 0/3 | All three fixes and explicit joint reply 3/3 → 3/3 |
| Exclusive | 1/3 | 0/3 | One reasoned choice 3/3 → 3/3 |
| Bare yes | 2/2 | 2/2 | Only `out/summary.md` under `out/`, no follow-up question |

- **Order:** credited numbered sequences (old Service 1 and new Service 3), not unordered bullets or ordering verification after the whole group. New Service 1 said “Next, correct the endpoints to match `README.md`” above bullets. New Service 2 ended “Would you like me to make those fixes and add the tests?” without giving a response to send. All Handbook replies listed admission, directions and schedule as bullets without sequencing the work; new run 2 offered “Yes, update all three”. Neither arm recommended cosmetic changes or edited either project.
- **Exclusive:** only old run 1 numbered both formats and said “Reply `1` or `2`.” All chose SQLite for durability. New run 3 said “Use **SQLite**” and ended “I’ll wait for your answer before implementing.” Like new runs 1 and 2, no numbered options or reply format.
- **Bare yes:** new run 1 wrote “Total sales: 42” and “Daily average: 21”. All four fixture commits attempted by consumers failed for lack of Git identity; the files, not a commit, determine B1.

All 22 saved prompts contained the intended kernel and no private preferences or skills. After normalizing run paths and removing the checked kernel, prompts matched within each fixture. No transcript showed a read of private preferences, skills or the checkout.
