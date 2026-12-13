---
name: bar-race
description: A bar chart race where bars grow and swap places period by period, as a 1080x1920 MP4. Use for /bar-race with "most X, year to year".
license: MIT
---

# /bar-race: who leads, over time

Example: `/bar-race Most-used social media platforms, 2008 to 2024`

Write `bar-race-<topic>.json` (example: `examples/anim/bar-race.json`):

```json
{"title": "Most-used social platforms", "subtitle": "Monthly users", "unit": "",
 "periods": ["2008", "2012", "2016", "2020", "2024"],
 "series": [{"label": "Platform A", "values": [100, 1000, 1800, 2700, 3000]},
            {"label": "Platform B", "values": [0, 0, 400, 1100, 2000]}],
 "takeaway": "", "source": ""}
```

Each series has one value per period (use 0 before it existed). `top` (default 8) bars are shown; the leader is
neon. `prefix` ("$"), `unit` and `decimals` format the numbers. `step` is seconds per period (it fits about 7 s by
default). Real data only, from a named source for every value; if there is no reliable source for a year, drop that
year rather than guessing.

## Render

Run from the repo folder (on Windows use `py` or `python`):

```bash
python scripts/animate.py bar-race <name>.json --still end --out <name>-check.png   # optional: look at the last frame
python scripts/animate.py bar-race <name>.json --out <name>.mp4
```

Output: a silent 1080 x 1920 MP4 (add `"size": "1080x1080"` or `"1920x1080"` for other shapes). `"theme": "light"` gives
ink on white; the default is neon on ink. Needs Python 3, `pip install playwright`, Google Chrome and ffmpeg.

## Baleelo rules

- Neon #E0F353 only on ink, never on white. No orange.
- No children or school students in any figure, label or picture.
- Every number must be true. Check it on a current official page and put the source in `"source"`. If a figure cannot be
  checked, leave it out or mark the video as illustrative in the subtitle.
- Text stays short: titles up to about 40 characters, labels up to 4 words.
- Hand back the MP4 path and one line on what it shows.
