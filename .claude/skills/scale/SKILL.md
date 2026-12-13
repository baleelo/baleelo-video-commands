---
name: scale
description: Two or three things drawn to true scale, then the camera pulls back to reveal the difference, as a 1080x1920 MP4. Use for /scale with "how big is X next to Y".
license: MIT
---

# /scale: true size, side by side

Example: `/scale How tall is One WTC next to the Pyramids, really?`

Write `scale-<topic>.json` (example: `examples/anim/scale.json`):

```json
{"title": "One WTC next to the Great Pyramid", "unit": "m",
 "items": [{"label": "Great Pyramid of Giza", "value": 139, "width": 230, "shape": "pyramid"},
           {"label": "One World Trade Center", "value": 541, "width": 61, "shape": "tower"}],
 "source": "Britannica, Port Authority NY NJ"}
```

`items`: 2 or 3 things, each `label`, `value` (height, true), optional `width` (true, same unit), `shape`: `tower`,
`pyramid`, `building`, `box`, `circle` (planets, balls: value is the diameter) or `person` (a stick figure).
The camera starts on the smallest and pulls back to show all. `takeaway` replaces the automatic "X is 3.9x taller" line
(write it yourself for widths or sizes that are not heights). `unit` default m.

## Render

Run from the repo folder (on Windows use `py` or `python`):

```bash
python scripts/animate.py scale <name>.json --still end --out <name>-check.png   # optional: look at the last frame
python scripts/animate.py scale <name>.json --out <name>.mp4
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
