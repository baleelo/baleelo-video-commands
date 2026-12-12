---
description: Burn captions from an .srt file
argument-hint: <video> [details]
---
Burn captions from an .srt file on the video the user names: $ARGUMENTS

Run, from this repository's folder:

    python scripts/vfx.py caption <video> <video>_caption.mp4 --srt FILE.srt

If there is no .srt, make one from the audio first (any transcription tool), timed per 2 to 4 words. Fill any missing value from what the user said, or ask once. Never overwrite the original video.
Tell the user where the new file is.
