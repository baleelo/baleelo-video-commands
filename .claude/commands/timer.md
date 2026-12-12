---
description: Put a running timer on screen
argument-hint: <video> [details]
---
Put a running timer on screen on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py timer <video> <video>_timer.mp4 --at START --end END

Ask for the start and end seconds if not given. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
