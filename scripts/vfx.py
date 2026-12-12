#!/usr/bin/env python3
"""Baleelo video commands: ten quick edits on any video with ffmpeg and Pillow.

  python vfx.py timer     in.mp4 out.mp4 --at 5 --end 15
  python vfx.py countdown in.mp4 out.mp4 --at 5 --from 10
  python vfx.py zoom      in.mp4 out.mp4 --at 8 --dur 1.5 [--amount 0.15]
  python vfx.py caption   in.mp4 out.mp4 --srt words.srt
  python vfx.py highlight in.mp4 out.mp4 --at 12 --dur 1.5 --text "WHY"
  python vfx.py broll     in.mp4 out.mp4 --at 20 --dur 4 --clip city.mp4 [--full]
  python vfx.py cut       in.mp4 out.mp4 [--min_silence 0.6]
  python vfx.py music     in.mp4 out.mp4 --file track.mp3 [--db -24]
  python vfx.py whoosh    in.mp4 out.mp4 --at 10
  python vfx.py progress  in.mp4 out.mp4 [--at 0] [--end 40]

Needs ffmpeg and ffprobe on PATH and Python with Pillow (pip install pillow).
Colours: neon #E0F353 with ink #141413 text (never white text on neon). Change INK / NEON below for your brand.
"""
import argparse, json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

INK, NEON, WHITE = (20, 20, 19, 255), (224, 243, 83, 255), (255, 255, 255, 255)


def probe(path):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                            "stream=width,height,r_frame_rate:format=duration", "-of", "json", path]))
    s = j["streams"][0]; n, d = s["r_frame_rate"].split("/")
    return s["width"], s["height"], float(n) / float(d), float(j["format"]["duration"])


def font(size):
    for f in ["C:/Windows/Fonts/seguibl.ttf", "C:/Windows/Fonts/arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/Library/Fonts/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-1500:])


def overlay(inp, out, at, end, draw):
    """Draw RGBA frames with draw(img, t_local, dur) and lay them over inp between at and end. Audio is copied."""
    W, H, fps, total = probe(inp); end = min(end, total); n = max(1, int(round((end - at) * fps)))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-i", inp, "-f", "rawvideo", "-pix_fmt", "rgba",
                          "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-", "-filter_complex",
                          f"[1:v]setpts=PTS-STARTPTS+{at}/TB[o];[0:v][o]overlay=eof_action=pass:format=auto[v]",
                          "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                          "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(im, i / fps, end - at); p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: sys.exit("ffmpeg overlay failed")


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def pill(d, cx, cy, text, f, fg, bg, pad=0.45):
    w = d.textlength(text, font=f); h = f.size; px = int(h * pad)
    d.rounded_rectangle((cx - w / 2 - px, cy - h / 2 - px * 0.6, cx + w / 2 + px, cy + h / 2 + px * 0.9), radius=int(h * 0.4), fill=bg)
    d.text((cx - w / 2, cy - h / 2 - h * 0.12), text, font=f, fill=fg)


def c_timer(a):
    W, H, _, _ = probe(a.inp); f = font(int(W * 0.07))
    def dr(im, t, dur):
        s = int(t); pill(ImageDraw.Draw(im), W * 0.78, H * 0.09, f"{s // 60:02d}:{s % 60:02d}", f, INK, NEON)
    overlay(a.inp, a.out, a.at, a.end, dr)


def c_countdown(a):
    W, H, _, _ = probe(a.inp); f = font(int(W * 0.28))
    def dr(im, t, dur):
        left = max(0, int(a.start) - int(t)); k = t % 1
        sc = 1.0 + 0.25 * (1 - ease(k / 0.3)); fs = font(int(f.size * sc))
        pill(ImageDraw.Draw(im), W / 2, H * 0.22, str(left), fs, INK, NEON, pad=0.3)
    overlay(a.inp, a.out, a.at, a.at + a.start + 0.9, dr)


def c_highlight(a):
    W, H, _, _ = probe(a.inp)
    def dr(im, t, dur):
        k = ease(t / 0.18) if t < dur - 0.2 else ease((dur - t) / 0.2)
        fs = font(int(W * 0.11 * (0.8 + 0.2 * k))); d = ImageDraw.Draw(im)
        pill(d, W / 2, H * 0.2, a.text.upper(), fs, INK, NEON + (), pad=0.35)
    overlay(a.inp, a.out, a.at, a.at + a.dur, dr)


def c_progress(a):
    W, H, _, total = probe(a.inp); end = a.end or total; bh = max(8, int(H * 0.008))
    def dr(im, t, dur):
        d = ImageDraw.Draw(im); d.rectangle((0, 0, W, bh + 4), fill=(20, 20, 19, 140))
        d.rectangle((0, 0, int(W * min(1, t / dur)), bh), fill=NEON)
    overlay(a.inp, a.out, a.at, end, dr)


def c_caption(a):
    W, H, _, _ = probe(a.inp); f = font(int(W * 0.065))
    cues = []
    for blk in re.split(r"\n\s*\n", open(a.srt, encoding="utf-8-sig").read().strip()):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)\s*\n(.+)", blk, re.S)
        if m:
            g = [int(x) for x in m.groups()[:8]]
            cues.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, m.group(9).replace("\n", " ").strip()))
    _, _, _, total = probe(a.inp)
    def dr(im, t, dur):
        cur = next((c for c in cues if c[0] <= t < c[1]), None)
        if cur: pill(ImageDraw.Draw(im), W / 2, H * a.y, cur[2], f, INK, (255, 255, 255, 235), pad=0.35)
    overlay(a.inp, a.out, 0, total, dr)


def c_zoom(a):
    W, H, _, _ = probe(a.inp); s, e, z = a.at, a.at + a.dur, a.amount
    k = f"{z}*gte(t,{s})*lte(t,{e})*min(1,min((t-{s})/0.15,({e}-t)/0.3))"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.inp, "-vf",
         f"scale=w='trunc({W}*(1+{k})/2)*2':h='trunc({H}*(1+{k})/2)*2':eval=frame,crop={W}:{H}",
         "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", a.out])


def c_broll(a):
    W, H, _, _ = probe(a.inp)
    if a.full: box, x, y = f"{W}:{H}", 0, 0
    else:
        bw = int(W * 0.86) // 2 * 2; bh = int(bw * 9 / 16) // 2 * 2; box, x, y = f"{bw}:{bh}", (W - bw) // 2, int(H * 0.12)
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.inp, "-i", a.clip, "-filter_complex",
         f"[1:v]trim=0:{a.dur},setpts=PTS-STARTPTS+{a.at}/TB,scale={box}:force_original_aspect_ratio=increase,crop={box}[b];"
         f"[0:v][b]overlay={x}:{y}:eof_action=pass[v]", "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "17",
         "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", a.out])


def c_whoosh(a):
    d = 1.1; st = max(0, a.at - d)
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.inp, "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.6:d={d}:r=48000",
         "-filter_complex", f"[1:a]highpass=f=300,lowpass=f=5000,volume='pow(t/{d},2.2)*if(gt(t,{d}-0.12),({d}-t)/0.12,1)':eval=frame,"
         f"volume={a.db}dB,adelay={int(st*1000)}|{int(st*1000)},aformat=channel_layouts=stereo[w];[0:a][w]amix=inputs=2:normalize=0:duration=first[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", a.out])


def c_music(a):
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.inp, "-stream_loop", "-1", "-i", a.file, "-filter_complex",
         f"[1:a]volume={a.db}dB,aformat=channel_layouts=stereo[m];[0:a]asplit[v1][v2];"
         "[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[d];[v2][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", a.out])


def c_cut(a):
    _, _, _, total = probe(a.inp)
    r = subprocess.run(["ffmpeg", "-i", a.inp, "-af", f"silencedetect=noise={a.noise}dB:d={a.min_silence}", "-f", "null", "-"], capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    keep, pos = [], 0.0
    for s, e in zip(ss, se):
        a0, b0 = s + 0.3, e - 0.25                      # keep breathing room after and before the words
        if b0 - a0 > 0.1:
            if a0 > pos: keep.append((pos, a0))
            pos = b0
    keep.append((pos, total))
    sel = "+".join(f"between(t,{x:.3f},{y:.3f})" for x, y in keep)
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.inp, "-vf", f"select='{sel}',setpts=N/FRAME_RATE/TB",
         "-af", f"aselect='{sel}',asetpts=N/SR/TB", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", a.out])
    print(f"kept {len(keep)} pieces, removed {total - sum(y - x for x, y in keep):.1f}s of silence")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["timer", "countdown", "zoom", "caption", "highlight", "broll", "cut", "music", "whoosh", "progress"])
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--at", type=float, default=0); ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--dur", type=float, default=1.5); ap.add_argument("--from", dest="start", type=float, default=10)
    ap.add_argument("--amount", type=float, default=0.15); ap.add_argument("--text", default="")
    ap.add_argument("--clip"); ap.add_argument("--full", action="store_true"); ap.add_argument("--srt"); ap.add_argument("--y", type=float, default=0.78)
    ap.add_argument("--file"); ap.add_argument("--db", type=float, default=-24)
    ap.add_argument("--min_silence", type=float, default=0.6); ap.add_argument("--noise", type=float, default=-35)
    a = ap.parse_args()
    if a.cmd == "timer" and a.end is None: a.end = a.at + 10
    if a.cmd == "whoosh" and a.db == -24: a.db = 0
    globals()["c_" + a.cmd](a); print("wrote", a.out)


if __name__ == "__main__":
    main()
