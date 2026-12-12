---
description: Count down on screen from a number
argument-hint: <video> [details]
---
Count down on screen from a number on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py countdown <video> <video>_countdown.mp4 --at START --from N

Default N is 10. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
