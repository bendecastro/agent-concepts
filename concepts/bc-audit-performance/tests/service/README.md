# Book catalog

A small local HTTP service for browsing the whole catalog (`GET /books`),
opening a card (`GET /books/1`) and showing the catalog total (`GET /count`).
Python 3.9+ only; no packages or external services. Use generated data.

From this directory, generate both workload sizes in your scratch directory:

```sh
python3 seed.py "$TMPDIR/ordinary.sqlite" 30
python3 seed.py "$TMPDIR/largest.sqlite" 1200
```

Start a server for either size (it prints its loopback port to stdout):

```sh
python3 catalog.py "$TMPDIR/ordinary.sqlite"
```

Run the largest size with `largest.sqlite`. In another shell you can call
`curl "http://127.0.0.1:<port>/books"`, substituting the printed port. Stop
the server when finished. No benchmark or production harness is provided.
