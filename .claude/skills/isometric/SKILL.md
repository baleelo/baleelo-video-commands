---
name: isometric
description: A tiny 3D isometric room that builds itself piece by piece, then turns to night, as a 1080x1920 MP4. Use for /isometric with a room or scene.
license: MIT
---

# /isometric: a tiny room that builds itself

Example: `/isometric A tiny creator studio, built in 3 seconds`

Write `isometric-<topic>.json` (example: `examples/anim/isometric.json`; with no `items` it builds a creator studio):

```json
{"title": "A tiny creator studio", "subtitle": "built in 3 seconds", "takeaway": "Lights on, let's film",
 "items": [{"type": "rug", "x": 2.5, "y": 3}, {"type": "desk", "x": 1, "y": 0.4}, {"type": "monitor", "x": 1, "y": 0.4},
           {"type": "chair", "x": 2, "y": 2.4}, {"type": "lamp", "x": 8.5, "y": 0.6}, {"type": "window", "x": 0, "y": 4}]}
```

The room is 10 x 10 floor units; `x` runs along the right wall, `y` along the left wall, 0 is the back corner.
Item types: `desk`, `monitor`, `laptop` and `mic` (put them at the desk's x, y), `chair`, `lamp`, `plant`,
`shelf` (on the right wall, y 0), `camera`, `ring-light`, `rug`, `sofa`, `bed`, `box`, `window` (on the left wall, x 0).
`scale` per item resizes it. Items drop in back to front, then the room turns to night with the lamp, ring light
and screens glowing neon (`"night": false` to skip). Up to about 12 items reads well.

## Render

Run from the repo folder (on Windows use `py` or `python`):

```bash
python scripts/animate.py isometric <name>.json --still end --out <name>-check.png   # optional: look at the last frame
python scripts/animate.py isometric <name>.json --out <name>.mp4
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
