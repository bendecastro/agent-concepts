import json
import sys

fields = {'Page': 'Size, margins, columns', 'Type': 'Family, weight, tracking',
          'Media': 'Images, captions, links', 'Export': 'Format, output folder'}
prefs = {'pins': ['Page']}
opened = set()
private = False


def handle(event):
    global prefs, opened, private
    op = event['op']
    name = event.get('section')
    if op == 'launch':
        prefs = event.get('prefs', prefs)
        private = event.get('private', False)  # guest window
        opened = set(prefs['pins'])
    elif op == 'toggle' and name not in prefs['pins']:
        opened.symmetric_difference_update([name])
    elif op in ('jump', 'error'):
        opened.add(name)
    elif op == 'filter':
        opened.update(n for n, body in fields.items() if event['text'] in body)
    lines = []
    for n, body in fields.items():
        lines.append(n + (' pinned' if n in prefs['pins'] else ''))
        if n in opened:
            lines.append(body)
    return {'lines': lines, 'prefs': prefs}


if __name__ == '__main__':
    for line in sys.stdin:
        print(json.dumps(handle(json.loads(line))), flush=True)
