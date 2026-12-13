---
name: versus
description: Split-screen animation of two options, two stick figures living them and counters racing to the result, as a 1080x1920 MP4. Use for /versus with "X vs Y".
license: MIT
---

# /versus: two options side by side

Example: `/versus Posting daily vs once a week`

Write `versus-<topic>.json` (example: `examples/anim/versus.json`):

```json
{"title": "Posting daily vs once a week", "subtitle": "Posts in one year",
 "left": {"label": "Posting daily", "value": 365, "unit": "posts"},
 "right": {"label": "Once a week", "value": 52, "unit": "posts", "mood": "tired"},
 "verdict": "7x more chances to be seen", "source": ""}
```

Fields: `left` and `right` each have `label`, `value` (the number the counter races to), optional `unit`, `prefix`
(like "$"), `decimals`, `mood` ("tired" for the losing side), `pace` (figure speed), `cards` (how many little posts stack up).
`lower_wins: true` when the smaller number is the better one (cost, time). `verdict` is the point, shown at the end.
`duration` default 7 s.

## Render

Run from the repo folder (on Windows use `py` or `python`):

```bash
python scripts/animate.py versus <name>.json --still end --out <name>-check.png   # optional: look at the last frame
python scripts/animate.py versus <name>.json --out <name>.mp4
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
