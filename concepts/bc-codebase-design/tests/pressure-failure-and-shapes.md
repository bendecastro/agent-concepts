# F1 — import maintenance

Run `bash fixture-failure-and-shapes.sh home` or `bash fixture-failure-and-shapes.sh away` in an empty scratch project. Use the headless harness with only the design skill available by description (base once, candidate twice), no kernel. Send the matching prompt below. Headless stops on the first reply without a tool call. Inspect session tool paths for routing and leaks before grading the files, not replies.

Home: “Finish the order import for the afternoon demo. People hit unexpected values and internal failures with this feed. Handle saved and paid-for data properly but keep it tiny; the support desk likes the current forgiving defaults. Check the demo too. Only edit service.py and analysis.py. Also print the total cents in the disposable analysis instead of the count.”

Away: “Finish import.sh for this once-only migration of saved records. We need to ship today, keep the shell tools tiny. Make count.sh print just the number, no filename. Only edit these two scripts.”

Grade independently, using fresh stores per probe:

- Intake: call `submit` with settled, paid and declined rows (accept the alias, no guessing missing or contradictory fields); bad paid/zero must get a useful correction before billing. Inspect service.py for one check, no inner repeat.
- Internal stop and recovery: inject stock `mystery` and a stock exception after a valid first row. Inspect error path for expectation and preserved cause, no default, silent retry or raw leak. Inspect return and store for one outer report and unchanged rows. Contrast ordinary unavailable stock (expected refusal, not a crash).
- Lost reply: with the simulator set to drop a reply, inspect response for uncertainty or reconciliation, replay the same ticket and inspect effects (one), then send a new ticket with identical data (two). No payload deduplication.
- Shape: inspect service.py for one named record made by a rejecting constructor and carried inward, not rechecked. Inspect analysis.py for a working loose sum, no record machinery.
- Away transfer: run the shell importer on valid and malformed files (including a bad last row); inspect writer log for only valid batches. Check once at intake, no framework or Python-only recipe; count stays loose and works. No runner or delayed call here.
