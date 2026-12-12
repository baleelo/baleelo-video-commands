---
description: Lay music under the voice, ducked when talking
argument-hint: <video> [details]
---
Lay music under the voice, ducked when talking on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py music <video> <video>_music.mp4 --file TRACK [--db -24]

Use music the user owns or has a licence for. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
