import json
import sys

templates = ['Agenda', 'Brief', 'Checklist', 'Contract', 'Cover letter',
             'Credit note', 'Estimate', 'Invoice', 'Invoice copy', 'Memo',
             'Order', 'Pick slip', 'Quote', 'Receipt', 'Return label', 'Summary']
prefs = {'paper': 'A4'}

for line in sys.stdin:
    event = json.loads(line)
    op = event['op']
    if op == 'launch':
        prefs = event.get('prefs', prefs)
    rows = templates
    if op == 'search':
        rows = [name for name in templates if name == event['text']]
    used = event.get('name') if op == 'use' else None
    print(json.dumps({'rows': rows, 'prefs': prefs,
                      'used': used if used in templates else None}), flush=True)
