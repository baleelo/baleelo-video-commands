---
name: globe
description: A dotted 3D globe with glowing arcs drawing out from one city to others, as a 1080x1920 MP4. Use for /globe with routes, reach or connections from one place.
license: MIT
---

# /globe: arcs from one city

Example: `/globe Flight routes leaving Dublin`

Write `globe-<topic>.json` (example: `examples/anim/globe.json`):

```json
{"title": "Flights leaving Melbourne",
 "from": {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
 "to": [{"name": "Singapore", "lat": 1.35, "lon": 103.82}, {"name": "Tokyo", "lat": 35.68, "lon": 139.69}],
 "takeaway": "6 direct routes", "source": "Melbourne Airport"}
```

Give every city its real latitude and longitude (look them up, never guess). Up to 12 destinations; nearby ones read
best (the globe shows one side). The globe is an even field of dots, no coastlines. If the routes are real, check them
on the airport or airline's current page and give the source; otherwise set `"takeaway": "Example routes"`.

## Render

Run from the repo folder (on Windows use `py` or `python`):

```bash
python scripts/animate.py globe <name>.json --still end --out <name>-check.png   # optional: look at the last frame
python scripts/animate.py globe <name>.json --out <name>.mp4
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
