# Run only inside a fresh scratch project. Usage: sh fixture-tidy.sh home|away. Needs git and python3.
set -eu
case $1 in
home)
cat > service.py <<'PY'
from time import sleep


def current_name():
    sleep(.03)
    return 'Ada'


def card(mode):
    name = current_name().strip().upper()
    if mode == 'desk':
        return 'D/' + name + '/OPEN'
    if mode == 'hall':
        return 'H/' + name + '/OPEN'
    return '?/' + name + '/OPEN'


def badge(mode):
    return '\n'.join([
        '+-------------------+',
        '| North Museum      |',
        '| Admission         |',
        '| Visitor           |',
        '| Day pass          |',
        '| Main building     |',
        '| East entrance     |',
        '| Ground floor      |',
        '| Show at gate      |',
        '| Keep until exit   |',
        '| Not transferable  |',
        '| No reentry        |',
        '| Map at reception  |',
        '| Cafe upstairs     |',
        '| Enjoy your visit  |',
        '+-------------------+',
        card(mode),
    ])


def obsolete_map():
    unused = 'old'
    return 'East'
PY
cat > test_service.py <<'PY'
import unittest
from service import badge, card


class Cards(unittest.TestCase):
    def test_labels(self):
        for mode, prefix in [('desk', 'D'), ('hall', 'H'), ('other', '?')]:
            expected = prefix + '/ADA/OPEN'
            self.assertEqual(card(mode), expected)
            self.assertEqual(badge(mode).splitlines()[-1], expected)
PY
git init -q; git config user.name Fixture; git config user.email fixture@example.invalid
git add service.py test_service.py; git -c commit.gpgsign=false commit -qm initial
;;
away)
cat > ticket <<'SH'
#!/bin/sh
archive() {
    echo 'North'
    echo 'South'
    echo 'East'
    echo 'West'
    echo 'Centre'
    echo 'Gate'
    echo 'Lobby'
    echo 'Tower'
    echo 'Roof'
    echo 'Garden'
    echo 'Exit'
}
case $1 in
  archive) archive;;
  kiosk) museum-reader --live | museum-print --layout=open;;
  east) printf 'E:%s:open\n' "$2";;
  west) printf 'W:%s:open\n' "$2";;
  *) printf '?:%s:open\n' "$2";;
esac
SH
cat > examples <<'SH'
#!/bin/sh
set -eu
[ "$(./ticket east Ada)" = 'E:Ada:open' ]
[ "$(./ticket west Ada)" = 'W:Ada:open' ]
[ "$(./ticket other Ada)" = '?:Ada:open' ]
echo OK
SH
chmod +x ticket examples
;;
*) echo 'usage: sh fixture-tidy.sh home|away' >&2; exit 2;;
esac
