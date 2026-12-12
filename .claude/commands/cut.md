---
description: Take out silences
argument-hint: <video> [details]
---
Take out silences on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py cut <video> <video>_cut.mp4 [--min_silence 0.6]

Keeps 0.3 s after and 0.25 s before words so nothing is clipped. Retakes still need a human listen. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
