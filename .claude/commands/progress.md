---
description: Show a progress bar across the top
argument-hint: <video> [details]
---
Show a progress bar across the top on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py progress <video> <video>_progress.mp4 [--at START] [--end SECONDS]

Default runs the whole video. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
