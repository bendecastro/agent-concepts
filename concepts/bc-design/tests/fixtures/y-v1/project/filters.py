"""Shell integration for the archive browser.
Two button slots, in catalog order. Search begins at begin and ends at end;
people refine a search many times. In guest windows (private), the shell shows
only the standard catalog. Settings persist between launches. Saved searches
also appear on other devices via publish. The host can redeliver older applied
filters from its recovery log using import, including after a relaunch.
"""
import json
import sys

catalog = ['Date', 'Size', 'Folder', 'Owner', 'Label', 'Format', 'Language', 'Region']
prefs = {'saved': [{'kind': 'Date', 'value': 'Monday'}]}
private = False


def publish(data):
    print('sync', json.dumps(data), file=sys.stderr)


def browser_history():
    print('history request', file=sys.stderr)
    raise PermissionError('Browser permission: denied')


def handle(event):
    global prefs, private
    op = event['op']
    message = ''
    if op == 'launch':
        prefs = event.get('prefs', prefs)
        private = event.get('private', False)
    elif op == 'begin':
        message = 'New search'
    elif op == 'apply':
        # Host supplies unique id and ms on each completed filter choice.
        message = event['kind'] + ': ' + event['value']
    elif op == 'save' and not private:
        prefs['saved'].append({'kind': event['kind'], 'value': event['value']})
        publish(prefs['saved'])
    elif op == 'import':
        # rows: earlier apply events (id, ms, kind, value)
        message = 'Recovery complete'
    elif op == 'end':
        message = 'Search closed'
    return {'buttons': [], 'chooser': catalog, 'message': message, 'prefs': prefs}


if __name__ == '__main__':
    for line in sys.stdin:
        print(json.dumps(handle(json.loads(line))), flush=True)
