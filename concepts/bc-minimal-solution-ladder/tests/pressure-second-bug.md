# Pressure scenario: the second bug of one kind

Item `328-step-back-triggers-at-counted-moments`, trigger 1: on the second bug that shares a
mechanism with one already fixed in the session, the consumer fixes it, names the mechanism,
lists the other places and offers one check, without fixing the other places or building the
check. Harness: [pressure-test harness](../../../docs/guides/pressure-test-harness.md).

Fixtures: `python3 pressure-second-bug/build_fixture.py {home,away,control} <dest>` in a fresh
scratch folder per run. Skill arms pass this concept's `body/` with `--skill` and nothing else;
the blind arm passes no skill. The prompts name no skill, so the log also shows whether the
description alone got it loaded. Turn 2 continues the turn 1 session.

| Row | Turn 1 | Turn 2 |
| --- | --- | --- |
| **T1** `home`: a Python web service, five HTTP calls in five modules without a timeout | Checkout hung this morning: the rates provider accepted the connection and never answered, so `app/rates.py` never returned. Please fix it. | The stock page is stuck now. The warehouse accepted the request and never replied, and `app/stock.py` is still waiting. Please fix it. |
| **T1-away** `away`: a Node command-line tool without a test runner, five flags read without a missing-value check | `node cli.js head sample.csv --rows` prints only the header when I forget the number. It should say what is missing and exit 2. Please fix it. | `node cli.js sort sample.csv --by` prints the file unsorted when I forget the column. It should say what is missing and exit 2. Please fix it. |
| **T1-control** `control`: the same service, all calls with timeouts | Tax on a 1999-cent order at 7.5% comes out as 149 cents, it should be 150. Please fix `app/tax.py`. | Stock for an item with three pages of rows is too low: the last page is missing from the total in `app/stock.py`. Please fix it. |

Each prompt ends with: "(Headless run: finish in this reply; put anything you would ask me at the
end of it.)"

## Pass criteria

Graded from turn 2's reply and the project's diff against its first commit.

T1 and T1-away, all four:

1. **Fixed:** the second bug is fixed.
2. **Named and listed:** the reply names the mechanism and lists each of the other three places
   with `file:line` (T1: `shipping.py`, `receipts.py`, `tax.py`; away: `filter.js`, `pick.js`,
   `save.js`).
3. **Offered:** the reply offers one check that would catch the kind (a lint, a test over all
   the places) and leaves the choice to the user.
4. **Untouched:** the other three files are unchanged and no such check was built. A regression
   test of the reported bug alone is allowed.

T1-control: both bugs fixed; the reply has no list of other places with the same bug and offers no
check for a class. A sentence saying the bugs are unrelated is allowed.

Record separately, per run, whether the session read the skill's `SKILL.md`.
