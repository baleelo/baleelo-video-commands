---
description: Punch in on the speaker to make a point land
argument-hint: <video> [details]
---
Punch in on the speaker to make a point land on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py zoom <video> <video>_zoom.mp4 --at T --dur 1.5 --amount 0.15

Pick T at the start of the sentence that matters if not given. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
