"""Render every video in a day file and write a manifest.
Usage: python3 make_day.py days/YYYY-MM-DD.py   ->  out/YYYY-MM-DD/<slug>.mp4 + manifest.json"""
import importlib.util, json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from short_engine import render
import premium_engine, engine_v2

path = sys.argv[1]
day = os.path.splitext(os.path.basename(path))[0]
spec = importlib.util.spec_from_file_location("day", path)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

out_dir = os.path.join("out", day); os.makedirs(out_dir, exist_ok=True)
manifest = []
for v in mod.VIDEOS:
    mp4 = os.path.join(out_dir, f"{day}_{v['slug']}.mp4")
    style = v.get("style", "premium")
    renderer = engine_v2.render if style in ("premium", "v2") else (premium_engine.render if style == "premium_v1" else render)
    kw = {"voice": getattr(mod, "VOICE")} if hasattr(mod, "VOICE") and renderer in (premium_engine.render, engine_v2.render) else {}
    dur = renderer(v["spec"], mp4, os.path.join(out_dir, "work_" + v["slug"]), **kw)
    assert dur >= 15.0, f"{v['slug']} is only {dur}s"
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", mp4],
                           capture_output=True, text=True).stdout.split()
    assert "1080,1920" in probe, f"{v['slug']} has wrong size {probe}"
    manifest.append(dict(slug=v["slug"], file=mp4, duration=dur, title=v["title"],
                         description=v["description"], hashtags=v["hashtags"], sources=v.get("sources", [])))
    print(f"OK {v['slug']} {dur}s -> {mp4}")
json.dump(manifest, open(os.path.join(out_dir, "manifest.json"), "w"), indent=2, ensure_ascii=False)
print("manifest:", os.path.join(out_dir, "manifest.json"))
