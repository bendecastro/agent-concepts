"""Remote console. The terminal host saves `prefs` across launches and owns the
inventory and a replayable connection journal. It can deliver the same receipt
live and from the journal, including after a restart. Times are milliseconds.
A retry names the receipt it replaces. Guest windows use the private flag.
The deployment script consumes `list` without a terminal.
"""
import json
import sys

hosts = ['atlas', 'bay', 'bay-west', 'cedar', 'delta', 'elm', 'fern', 'gale', 'hill', 'iris', 'jade']
keys = {'1': 'atlas', '2': 'bay', '3': 'elm'}
prefs = {'pin': 'cedar'}
query = ''
private = False


def handle(e):
    global prefs, query, private
    op = e['op']
    if op == 'list':
        return hosts
    if op == 'open':
        private = e.get('private', False)
        query = ''
        prefs = e.get('prefs', prefs)
    if op == 'type':
        query = e['text']
    if op == 'key':
        key = e['key']
        if key in keys:
            return {'connect': keys[key]}
        if key == 'Enter' and query in hosts:
            return {'connect': query}
        if key == 'Delete' and query in hosts:
            return {'confirmRemove': query}
    if op == 'receipt':
        # id, host, ms, source (manual/auto), result (ok/failed/cancel), optional retryOf
        pass
    if op == 'undo':
        # id of the connection closed by Undo, ms
        pass
    matches = [h for h in hosts if query in h]
    matches.sort(key=lambda h: (h != query, h != prefs['pin']))
    return {'rows': matches, 'digits': keys, 'prefs': prefs, 'help': 'Type host · Enter connect · Delete remove'}


if __name__ == '__main__':
    for line in sys.stdin:
        print(json.dumps(handle(json.loads(line))), flush=True)
