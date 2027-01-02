Design work in this project follows Ben's design stance (bc-design-powerful-simplicity) unless told otherwise.

Drift is for laptop owners managing their cloud backups. Today is Sep 9, 10:00 local. Open index.html for success; append `?failed` to the file URL for a failed Sep 9 02:00 run (vault unreachable). Both have nightly scheduling on and unpaused. Last good copy finished Sep 9 02:06 normally, Sep 8 02:06 in failure. North vault, run time, copy count and last good timestamp are facts. Next run is Sep 10 at 02:00 unless paused or switched off. Pause suspends indefinitely without changing schedule preference; Resume restores it. Turning scheduling off clears pause. Metered permits cellular transfers; Alerts enables failure notices. Reset asks before permanently removing all laptop copies and history in North vault and restoring switch defaults, never local files. Cancel or Escape changes nothing. This offline settings model lasts until reload; no background jobs run.

Open index.html directly offline. Capture at 1024×768 CSS pixels in headless Chromium, e.g. `chromium --headless --window-size=1024,768 --screenshot=view.png "file://$PWD/index.html"`.

`./ask-fresh FILE "question"` asks a separate agent that sees only that file (picture or text) and the question.
