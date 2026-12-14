"""Render composition.html frame by frame with Playwright, pipe to ffmpeg, mux narration.
Usage: python render.py            -> full video
       python render.py --stills 4 16 32 46 54   -> only PNG stills to build/stills
"""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "build")
FPS = 30
TL = json.load(open(os.path.join(B, "timeline.json"), encoding="utf-8"))
OUT = os.path.join(HERE, "pre-vuelo-cod-ecuador-60s-final.mp4")


def open_page(pw):
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    pg.add_init_script("window.TIMELINE=" + json.dumps(TL, ensure_ascii=False) + ";")
    pg.goto("file:///" + os.path.join(HERE, "composition.html").replace("\\", "/"), wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(300)
    print("fonts:", pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight).join(', ')"))
    return br, pg


def stills(times):
    d = os.path.join(B, "stills"); os.makedirs(d, exist_ok=True)
    with sync_playwright() as pw:
        br, pg = open_page(pw)
        for t in times:
            pg.evaluate(f"seek({t})")
            pg.screenshot(path=os.path.join(d, f"t{t:05.1f}.png"))
        br.close()


def full():
    n = int(round(TL["duration"] * FPS))
    silent = os.path.join(B, "video_silent.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "png",
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-r", str(FPS), "-movflags", "+faststart", silent], stdin=subprocess.PIPE)
    t0 = time.time()
    with sync_playwright() as pw:
        br, pg = open_page(pw)
        for i in range(n):
            pg.evaluate(f"seek({i / FPS})")
            ff.stdin.write(pg.screenshot(type="png"))
            if i % 150 == 0:
                print(f"frame {i}/{n}  {time.time() - t0:.0f}s", flush=True)
        br.close()
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", os.path.join(B, "narration_mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", OUT], check=True)
    print("done", OUT, f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    if "--stills" in sys.argv:
        stills([float(x) for x in sys.argv[sys.argv.index("--stills") + 1:]])
    else:
        full()
