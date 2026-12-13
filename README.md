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

## Animation skills (by Maverick Maltin, in Baleelo colours)

Five skills in `.claude/skills` that make a finished 5 to 7 second vertical animation (1080 x 1920 MP4) from one line.
They are from Maverick Maltin's free [claude-animate-skills](https://github.com/maverickmaltin/claude-animate-skills)
(MIT licence, kept in `.claude/skills/LICENSE-maverick-maltin.txt`), with Baleelo colours as the default: neon on ink,
ink on white, never neon on white, no orange.

| Skill | What it makes | Example |
|---|---|---|
| /minimal-graphics | An idea explained with simple shapes and moving dots | `/minimal-graphics how compound interest works` |
| /stick-figure | A stick-figure cartoon that acts out an idea | `/stick-figure why are yawns contagious?` |
| /graph | A chart that builds itself from your numbers | `/graph TikTok 46K, YouTube 69K, Instagram 86K` |
| /map-route | A 3D map with a route drawn between two places | `/map-route Flinders Street Station to the MCG` |
| /breakdown | A product turning in 3D and pulling apart, every part labelled | `/breakdown` with a photo of your phone |

They need Python 3, Google Chrome and `pip install playwright` (the skill checks this and says what is missing).
/map-route looks up places and routes on the free OpenStreetMap services. Previews are in `docs/previews`.
Maverick's sixth skill, /zachdfilms, is not included: it needs paid Higgsfield credits.

## Our own animation commands

Five more, written by Baleelo, in `.claude/skills` over one renderer (`scripts/animate.py` and the pages in `scripts/anim`).
Each makes a silent 1080 x 1920 MP4 on your computer, neon on ink by default (`"theme": "light"` for ink on white).

| Command | What it makes | Example |
|---|---|---|
| /versus | Split screen, two stick figures living two options, counters racing to the result | `/versus Posting daily vs once a week` |
| /scale | Two things drawn to true scale, then the camera pulls back | `/scale How tall is One WTC next to the Pyramids?` |
| /isometric | A tiny 3D room that builds itself piece by piece, then turns to night | `/isometric A tiny creator studio` |
| /globe | A dotted 3D globe with glowing arcs from one city | `/globe Flight routes leaving Dublin` |
| /bar-race | Bars that race and swap places year by year | `/bar-race Most-used social platforms, 2008 to 2024` |

Example specs are in `examples/anim`. Run one yourself: `python scripts/animate.py versus examples/anim/versus.json`.

## Licence

MIT. Free to use and change. The animation skills keep Maverick Maltin's MIT licence and credit. Use only music and footage you have the right to use.

Made by Baleelo. Learn AI. Stay Human.
