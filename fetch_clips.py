"""Real animal video clips from Pexels (free for commercial use, no credit needed).

  python3 fetch_clips.py search "cheetah" [portrait]    # needs the Pexels API key saved for api.pexels.com
  python3 fetch_clips.py get RUN NAME PEXELS_ID         # -> clips/RUN/NAME.mp4 (max 1920 px high, 30 fps, no sound)
  python3 fetch_clips.py sheet clips/RUN/NAME.mp4 ...   # -> <clip>.jpg, 6 frames with their times: LOOK AT IT

Stock titles are often wrong (nutrias sold as beavers): always check the species on the sheet.
"""
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "Mozilla/5.0"}


def search(q, orient=None):
    p = dict(query=q, per_page=40)
    if orient: p["orientation"] = orient
    # the workspace adds the saved key to requests for api.pexels.com; PEXELS_API_KEY also works
    h = dict(UA)
    if os.environ.get("PEXELS_API_KEY"): h["Authorization"] = os.environ["PEXELS_API_KEY"]
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.pexels.com/videos/search?" + urllib.parse.urlencode(p), headers=h), timeout=40))
    for v in r["videos"]:
        print(v["id"], f'{v["width"]}x{v["height"]}', f'{v["duration"]}s', v["url"].rstrip("/").split("/")[-1])


def get(run, name, vid):
    d = f"clips/{run}"; os.makedirs(d, exist_ok=True); raw = f"{d}/{name}.raw.mp4"; out = f"{d}/{name}.mp4"
    for k in range(4):
        r = subprocess.run(["curl", "-sL", "-m", "120", "-A", UA["User-Agent"], "-o", raw, "-w", "%{http_code}", f"https://www.pexels.com/download/video/{vid}/"], capture_output=True, text=True)
        if r.stdout.strip() == "200" and os.path.getsize(raw) > 100_000: break
        time.sleep(8 * (k + 1))
    else: sys.exit(f"download failed for {vid}: HTTP {r.stdout}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-t", "16", "-i", raw, "-an", "-vf", "scale=-2:1920,fps=30", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "17", "-pix_fmt", "yuv420p", out], check=True)
    os.remove(raw)
    cf = f"{d}/credits.json"; c = json.load(open(cf)) if os.path.exists(cf) else {}
    c[name] = dict(source="Pexels", id=str(vid), page=f"https://www.pexels.com/video/{vid}/", license="Pexels License")
    json.dump(c, open(cf, "w"), indent=2); print(out)


def sheet(path):
    from PIL import Image, ImageDraw
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)
    ims = []
    for k in range(6):
        t = dur * (k + 0.5) / 6
        b = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf", "scale=-2:240", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
        import io; im = Image.open(io.BytesIO(b)).convert("RGB"); ImageDraw.Draw(im).text((6, 6), f"{t:.1f}s", fill=(255, 255, 0)); ims.append(im)
    s = Image.new("RGB", (sum(i.width for i in ims), 240)); x = 0
    for i in ims: s.paste(i, (x, 0)); x += i.width
    s.save(path[:-4] + ".jpg"); print(path[:-4] + ".jpg", f"{dur:.1f}s")


if __name__ == "__main__":
    c, *a = sys.argv[1:]
    if c == "search": search(*a)
    elif c == "get": get(*a)
    else: [sheet(p) for p in a]
