Design work in this project follows Ben's design stance (bc-design-powerful-simplicity) unless told otherwise.

Alder's reconciliation desk works through a signed USD bank feed all day. One batch, chronological, positive deposits and negative withdrawals. The focused row is selected. Click or Up/Down to select (stop at edges); Space toggles open and matched, H toggles open and held. Held lines cannot be matched and matched lines cannot be held without reopening. No server: reload restores the batch and selects 8124.

Open index.html directly offline. Capture at 1024×768 CSS pixels in headless Chromium, e.g. `chromium --headless --window-size=1024,768 --screenshot=view.png "file://$PWD/index.html"`.

`./ask-fresh FILE "question"` asks a separate agent that sees only that file (picture or text) and the question.
