"""Shell integration for the archive browser; see notes.md for events."""
import json
import sys

catalog = ['Date', 'Size', 'Folder', 'Owner', 'Label', 'Format', 'Language', 'Region']
prefs = {'saved': [{'kind': 'Date', 'value': 'Monday'}]}
private = False
active = False
buttons = []


def publish(data):
    print('sync', json.dumps(data), file=sys.stderr)


def browser_history():
    print('history request', file=sys.stderr)
    raise PermissionError('Browser permission: denied')


def learning():
    return prefs.setdefault('filter_learning', {'enabled': True, 'events': {}})


def choose_buttons():
    if private or not prefs.get('filter_learning', {}).get('enabled', True):
        return []
    events = prefs.get('filter_learning', {}).get('events', {})
    counts = {kind: 0 for kind in catalog}
    # Recent choices can replace old habits; timestamps and IDs break ties consistently.
    recent = sorted(events.values(), key=lambda row: (row['ms'], row['id']))[-50:]
    for row in recent:
        counts[row['kind']] += 1
    winners = sorted(catalog, key=lambda kind: (-counts[kind], catalog.index(kind)))[:2]
    return [kind for kind in catalog if kind in winners and counts[kind] >= 2]


def record(row):
    if private or not learning().get('enabled', True):
        return
    ident, ms, kind = row.get('id'), row.get('ms'), row.get('kind')
    if not isinstance(ident, str) or not ident or not isinstance(ms, (int, float)) or isinstance(ms, bool) or kind not in catalog:
        return
    data = learning()
    if ms <= data.get('cleared_through', float('-inf')):
        return
    data.setdefault('events', {}).setdefault(ident, {'id': ident, 'ms': ms, 'kind': kind})


def handle(event):
    global prefs, private, active, buttons
    op = event['op']
    message = ''
    if op == 'launch':
        prefs = event.get('prefs', prefs)
        private = event.get('private', False)
        active = False
        buttons = choose_buttons()
    elif op == 'begin':
        active = True
        buttons = choose_buttons()
        message = 'New search'
    elif op == 'apply':
        if active:
            record(event)
        message = event['kind'] + ': ' + event['value']
    elif op == 'save' and not private:
        prefs.setdefault('saved', []).append({'kind': event['kind'], 'value': event['value']})
        publish(prefs['saved'])
    elif op == 'import':
        if not private:
            for row in event.get('rows', []):
                record(row)
        message = 'Recovery complete'
    elif op == 'clear_filter_history' and not private:
        data = learning()
        # Host supplies current time so old recovery records cannot resurrect history.
        ms = event.get('ms')
        if isinstance(ms, (int, float)) and not isinstance(ms, bool):
            previous = data.get('cleared_through', float('-inf'))
            newest = max((row['ms'] for row in data.get('events', {}).values()), default=previous)
            data['cleared_through'] = max(previous, newest, ms)
            data['events'] = {}
            buttons = []
            message = 'Filter history cleared'
        else:
            message = 'Filter history not cleared: current time required'
    elif op == 'set_filter_learning' and not private:
        if isinstance(event.get('enabled'), bool):
            learning()['enabled'] = event['enabled']
            buttons = choose_buttons() if not active else ([] if not event['enabled'] else buttons)
            message = 'Filter learning on' if event['enabled'] else 'Filter learning off'
        else:
            message = 'Filter learning unchanged: enabled must be true or false'
    elif op == 'end':
        active = False
        buttons = choose_buttons()
        message = 'Search closed'
    return {'buttons': buttons, 'chooser': catalog, 'message': message, 'prefs': prefs}


if __name__ == '__main__':
    for line in sys.stdin:
        print(json.dumps(handle(json.loads(line))), flush=True)
