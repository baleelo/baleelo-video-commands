---
description: Drop a whoosh on a transition
argument-hint: <video> [details]
---
Drop a whoosh on a transition on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py whoosh <video> <video>_whoosh.mp4 --at T

The whoosh peaks at T. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
