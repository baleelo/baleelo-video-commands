# Baleelo video commands for Claude Code

Ten slash commands that edit a video for you inside Claude Code. Type the command, name your video, and Claude runs the edit.

| Command | What it does |
|---|---|
| /timer | Puts a running timer on screen |
| /countdown | Counts down from any number you choose |
| /zoom | Pushes in on your face to make a point land |
| /caption | Adds captions as you speak (from an .srt file) |
| /highlight | Makes a keyword pop on screen |
| /b-roll | Covers what you're saying with your footage |
| /cut | Takes out the silences |
| /music | Adds background music that dips under your voice |
| /whoosh | Drops in a whoosh on a transition |
| /progress | Shows a bar so viewers know how far through they are |

## Install

1. Install [ffmpeg](https://ffmpeg.org/download.html) and Python 3, then run `pip install pillow`.
2. Download this repository (green Code button, Download ZIP) and unzip it.
3. Open the folder in Claude Code. The commands show when you type `/`.

Example: `/countdown my-video.mp4 from 5 at 3 seconds`

Each command writes a new file next to your video and never changes the original. You can also run any of them yourself:

    python scripts/vfx.py countdown my-video.mp4 out.mp4 --at 3 --from 5

## Colours

Neon #E0F353 with dark ink text. Change `INK` and `NEON` at the top of `scripts/vfx.py` to use your own colours.

## Licence

MIT. Free to use and change. Use only music and footage you have the right to use.

Made by Baleelo. Learn AI. Stay Human.
