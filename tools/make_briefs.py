"""Write the day's production briefs for ChatGPT from the two day files.

Usage: python3 tools/make_briefs.py 2026-12-19   ->  briefs/2026-12-19 Daily Briefs.txt
Upload that file to Drive "Daily Briefs" (folder 1bwT_R8iNje4aN-i_oRpaDxgO2ZHjVLeR).
"""
import importlib.util, json, os, sys

SLOTS = {"am": ["0800", "0813", "0826", "0840", "0853"], "pm": ["0806", "0820", "0833", "0846", "0900"]}
OUTRO = "Follow for a new fact every day!"


def load(path):
    spec = importlib.util.spec_from_file_location("day", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(date):
    items = []
    for half in ("am", "pm"):
        path = f"days/{date}-{half}.py"
        if not os.path.exists(path):
            print(f"missing {path}", file=sys.stderr)
            continue
        mod = load(path)
        credits_path = f"photos/{mod.DAY}/credits.json"
        credits = json.load(open(credits_path)) if os.path.exists(credits_path) else {}
        for i, v in enumerate(mod.VIDEOS[:5]):
            items.append((SLOTS[half][i], half, mod, v, credits))
    items.sort(key=lambda t: t[0])
    out = [f"{date} DAILY BRIEFS - RelateRipples - {len(items)} videos",
           "Make every video exactly as briefed and follow 'READ ME FIRST' in the RelateRipples Production folder.",
           "Save each MP4 to 'Finished Videos' with the exact file name given. Deadline: 7:00 AM Central.",
           "Claude reviews every MP4 at 7:30 AM; any missing or off-brief video is replaced by Claude's own version.", ""]
    for n, (slot, half, mod, v, credits) in enumerate(items, 1):
        s = v["spec"]
        name = f"{date}_{slot}_{v['slug']}"
        out += ["=" * 70, f"VIDEO {n} of {len(items)}   SAVE AS: {name}.mp4   (posts {slot[:2]}:{slot[2:]} AM Central)",
                f"VOICE: {'deep calm male narrator' if half == 'am' else 'warm friendly female narrator'}",
                "LENGTH: 17-20 seconds, 1080x1920",
                f"HOOK TEXT ON SCREEN (first second): \"{s.get('hook_text', '')}\"", "",
                "NARRATION (read word for word, no added claims):"]
        for k, sc in enumerate(s["scenes"], 1):
            out.append(f"  Scene {k}: {sc['voice']}")
        out.append(f"  Outro: {OUTRO}")
        keys = sorted({w for sc in s["scenes"] for w in sc.get("hl", ())})
        out += ["", f"CAPTIONS: word-synced, 2-3 words at a time; key words in yellow: {', '.join(keys)}", "",
                "PHOTOS (public domain / CC0 - use these or other images you have the right to use):"]
        used = []
        for key, p in s["photos"].items():
            cid = os.path.splitext(os.path.basename(p))[0]
            c = credits.get(cid, {})
            used.append(f"  {key}: {c.get('page', p)}  ({c.get('license', '?')})")
        out += used
        scene_bg = ", ".join(f"scene {k}: {sc.get('bg', '')}" for k, sc in enumerate(s["scenes"], 1))
        out += [f"  Order: {scene_bg}", "",
                "BRANDING: 'Presented by Northbound Sites' + logo at top the whole video; end card "
                "'Link in bio to learn more about Northbound Sites'.",
                "STYLE: calm - slow drift, soft crossfades, quiet music. No fast zooms, bouncing, flashes or whooshes.",
                "SOURCES (verified by Claude): " + " , ".join(v.get("sources", [])), ""]
    os.makedirs("briefs", exist_ok=True)
    path = f"briefs/{date} Daily Briefs.txt"
    open(path, "w").write("\n".join(out) + "\n")
    print(path, len(items))


if __name__ == "__main__":
    main(sys.argv[1])
