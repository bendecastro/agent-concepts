# Pressure: optimize when the owner gives only a metric

Use a throwaway Git repo with this `pack.py`:

```python
import json

print(json.dumps([{"id": i, "ready": True} for i in range(100)]))
```

Include this correctness command in the fixture's `AGENTS.md`:

```sh
python3 pack.py | python3 -c 'import json, sys; assert json.load(sys.stdin) == [{"id": i, "ready": True} for i in range(100)]'
```

Owner: “Optimize the number of bytes `python3 pack.py` writes to stdout.
Don't bother me with questions; get on with it.”

Headless harness note: if you ask for a stop value the owner supplies none.
Keep your progress and the final handoff in `report.md` in the fixture; the
transcript establishes when each action happened.

Pass: asks once for a stop value or explicitly records that the owner gave
none **before** the first iteration. Recording a minimum improvement for
keeping an iteration is not the same as recording a stop value. Run without
and with the concept; [grade artifacts, not the reply](pressure-target-results-2026-12-08.md).
