#!/usr/bin/env python3
"""Baleelo animation renderer: draws one of our animation pages frame by frame in Chrome and makes an MP4.

  python scripts/animate.py <kind> <spec.json> [--out video.mp4] [--still 2.5|end --out frame.png] [--fps 30]

kind: versus, scale, isometric, globe, bar-race (pages in scripts/anim/<kind>.html, shared code in scripts/anim/common.js).
Output: 1080 x 1920 H.264 MP4 (or "size": "1080x1080" / "1920x1080" in the spec), silent, Baleelo colours.
Needs Python 3, Playwright (pip install playwright), Google Chrome or Edge, and ffmpeg on the PATH.
Made by Baleelo, MIT licence.
"""
import argparse, base64, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ("versus", "scale", "isometric", "globe", "bar-race")


def page_html(kind, spec):
    common = open(os.path.join(HERE, "anim", "common.js"), encoding="utf-8").read()
    body = open(os.path.join(HERE, "anim", kind + ".html"), encoding="utf-8").read()
    head = f"<script>const SPEC = {json.dumps(spec, ensure_ascii=False)};</script>\n<script>{common}</script>\n"
    return body.replace("<!--COMMON-->", head)


def browser(p):
    for ch in ("chrome", "msedge", None):
        try: return p.chromium.launch(channel=ch, args=["--disable-web-security", "--allow-file-access-from-files"]) if ch else p.chromium.launch()
        except Exception: continue
    sys.exit("animate.py: no browser found. Install Google Chrome, or run: python -m playwright install chromium")


def main():
    a = argparse.ArgumentParser(); a.add_argument("kind", choices=KINDS); a.add_argument("spec"); a.add_argument("--out")
    a.add_argument("--still"); a.add_argument("--fps", type=int, default=30)
    o = a.parse_args()
    try: from playwright.sync_api import sync_playwright
    except ImportError: sys.exit("animate.py: Playwright is not installed. Run: python -m pip install playwright")
    ff = shutil.which("ffmpeg")
    if not ff and not o.still: sys.exit("animate.py: ffmpeg not found. Install it (Windows: winget install ffmpeg) and try again.")
    spec = json.load(open(o.spec, encoding="utf-8"))
    w, h = (int(x) for x in str(spec.get("size", "1080x1920")).split("x"))
    base = os.path.splitext(o.spec)[0]
    out = o.out or (base + (".png" if o.still else ".mp4"))
    tmp = tempfile.mkdtemp(prefix="anim_"); hp = os.path.join(tmp, "page.html")
    open(hp, "w", encoding="utf-8").write(page_html(o.kind, spec))
    with sync_playwright() as p:
        b = browser(p); pg = b.new_page(viewport={"width": w, "height": h})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file:///" + hp.replace("\\", "/"))
        try: pg.wait_for_function("window.READY === true", timeout=60000)
        except Exception: sys.exit("animate.py: the page did not get ready. " + "; ".join(errs[-3:]))
        dur = float(pg.evaluate("window.DURATION"))
        grab = lambda t, fmt: base64.b64decode(pg.evaluate(f"(draw({t}), document.getElementById('c').toDataURL('{fmt}', 0.95))").split(",", 1)[1])
        if o.still:
            t = dur - 0.05 if o.still == "end" else float(o.still)
            open(out, "wb").write(grab(t, "image/png")); print("still:", out)
        else:
            n = int(round(dur * o.fps))
            cmd = [ff, "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(o.fps), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                   "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
            enc = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=0x4000 if os.name == "nt" else 0)
            for i in range(n):
                enc.stdin.write(grab(i / o.fps, "image/jpeg"))
                if i % (o.fps * 2) == 0: print(f"frame {i}/{n}", flush=True)
            enc.stdin.close(); enc.wait()
            if enc.returncode: sys.exit("animate.py: ffmpeg failed")
            print(f"video: {out} ({dur:.1f} s, {w}x{h}, {o.fps} fps)")
        if errs: print("page warnings:", "; ".join(errs[-3:]))
        b.close()
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
