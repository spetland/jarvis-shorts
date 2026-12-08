"""Find and download free photos from Wikimedia Commons (public domain / CC0 ONLY), politely.
  python3 fetch_photos.py search "snowflake macro"             -> lists usable candidates
  python3 fetch_photos.py get YYYY-MM-DD NAME "File:Title.jpg"   -> photos/YYYY-MM-DD/NAME.jpg (+ credits.json)
Wikimedia rate-limits hard: this waits between requests and backs off on HTTP 429."""
import json, os, sys, time, urllib.parse, urllib.request

UA = "JarvisShortsBot/1.0 (educational YouTube Shorts; https://github.com/spetland/jarvis-shorts)"
API = "https://commons.wikimedia.org/w/api.php"
OK_LICENSES = ("public domain", "cc0", "pd-")

def fetch(url, tries=5):
    for k in range(tries):
        time.sleep(4 + k * 20)
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except Exception as e:
            print(f"  retry {k + 1}/{tries}: {str(e)[:70]}", file=sys.stderr)
    raise SystemExit("FAILED: " + url)

def info(params, width=1280):
    q = dict(action="query", format="json", prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=width, **params)
    return json.loads(fetch(API + "?" + urllib.parse.urlencode(q))).get("query", {}).get("pages", {}).values()

def usable(p):
    ii = p["imageinfo"][0]; m = ii["extmetadata"]
    lic = m.get("LicenseShortName", {}).get("value", "")
    return (any(k in lic.lower() for k in OK_LICENSES) and ii["width"] >= 1000 and ii["height"] >= 1000
            and p["title"].lower().endswith((".jpg", ".jpeg", ".png"))), lic

if sys.argv[1] == "search":
    for p in info(dict(generator="search", gsrnamespace=6, gsrlimit=40, gsrsearch=sys.argv[2])):
        ok, lic = usable(p)
        if ok:
            ii = p["imageinfo"][0]
            print(f'{p["title"]} | {ii["width"]}x{ii["height"]} | {lic}')
elif sys.argv[1] == "get":
    day, name, title = sys.argv[2], sys.argv[3], sys.argv[4]
    p = next(iter(info(dict(titles=title))))
    ok, lic = usable(p)
    if not ok: raise SystemExit(f"NOT ALLOWED (license '{lic}' or too small): {title}")
    ii = p["imageinfo"][0]
    if ii["width"] <= 1280:  # originals are rate-limited; always use a standard thumbnail size
        p = next(iter(info(dict(titles=title), width=960))); ii = p["imageinfo"][0]
    url = ii["thumburl"].split("?")[0]
    data = fetch(url)
    if data[:3] != b"\xff\xd8\xff" and data[:4] != b"\x89PNG": raise SystemExit("not an image: " + data[:80].decode("latin1"))
    d = os.path.join("photos", day); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, name + ".jpg"); open(out, "wb").write(data)
    cred_path = os.path.join(d, "credits.json")
    cred = json.load(open(cred_path)) if os.path.exists(cred_path) else {}
    import re
    artist = " ".join(re.sub("<[^>]+>", "", ii["extmetadata"].get("Artist", {}).get("value", "")).split())
    cred[name] = dict(title=title, license=lic, artist=artist, page=ii["descriptionurl"])
    json.dump(cred, open(cred_path, "w"), indent=1)
    print("OK", out, lic, artist)
