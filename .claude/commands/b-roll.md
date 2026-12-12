---
description: Cover a moment with matching footage
argument-hint: <video> [details]
---
Cover a moment with matching footage on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py broll <video> <video>_broll.mp4 --at T --dur SECONDS --clip CLIP.mp4 [--full]

Use the user's own footage first; only real footage they have the right to use. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
