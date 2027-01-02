# Filter panel protocol

Run `python3 filters.py`; send one JSON event per line. Each response contains `buttons`, the complete `chooser` in catalog order, `message`, and updated `prefs`. Persist and return prefs on `launch` for each profile. `launch` accepts `prefs` and `private`; `begin` starts a search, `apply` supplies a completed choice (`id` unique string, `ms` timestamp in milliseconds, `kind`, `value`), `end` closes it. `save` saves a kind and value and publishes saved searches; `import` accepts `rows` of earlier apply events. Existing commands remain available.

Up to two buttons reflect the most-used kinds among the latest 50 recorded choices, requiring two choices per kind. Ties and display order follow the catalog. Buttons update between searches, not during one; the complete chooser stays available. Duplicate IDs count once, including imports. Only kind, ID and time are retained, never filter values. Learning is per profile and is not published. Private windows show the standard chooser, never learn, and cannot change learning settings or history.

`set_filter_learning` with Boolean `enabled` pauses or resumes learning and hides or restores shortcuts; it does not erase history. `clear_filter_history` with current `ms` erases learned evidence without changing saved searches. Recovery entries at or before that time (or the newest previously recorded time, whichever is later) are ignored. The host must supply a trustworthy current timestamp and unique IDs. Clearing hides shortcuts immediately; later choices can teach again. Neither command changes private windows.

Original request: Let the filters I use most get their own buttons.

At the desk: one operator keeps opening the chooser for Region and Language, alternating imports from two branches. Another usually needs Owner and Label, with the occasional Size. They work in separate profiles. The browser permissions page shows History: denied. The extension has no network connection of its own.
