---
description: Pop a keyword on screen
argument-hint: <video> [details]
---
Pop a keyword on screen on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py highlight <video> <video>_highlight.mp4 --at T --dur 1.5 --text "WORD"

One to three words. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
