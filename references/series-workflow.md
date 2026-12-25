# Series workflow

A standalone plan uses `"series_id": null` and omits `part_number` and
`label`. A series plan uses a lowercase ID and a positive part number.

    {"series_id": "moon-station", "part_number": 2, "label": "Part 2"}

After the user approves a series, initialize its bible from the skill root.

    python3 scripts/reel.py series init moon-station --title "Moon Station"
    python3 scripts/reel.py series show moon-station
    python3 scripts/reel.py history --series moon-station

The bible lives at `memory/series/moon-station/series_bible.json`. Edit it
after approval to record canon, timeline and open threads. Keep planned ideas
separate. A new series gets a separate folder. Existing archive entries with no
series ID are treated as standalone.

Global history remains available for originality checks. Read summaries across
reels to avoid repeating distinctive stories. Load canon only for the selected
series. Use `history --oneshot` for standalone history.

Archiving infers the series ID and part from the plan. An optional
`--series ID` on archive must match the plan. A series part already in the
archive cannot be archived again.

All renderers show a series badge only when the plan has a series ID and part
number. A custom label is optional. Watermarks are separately opt-in through
the plan's `watermark` field.
