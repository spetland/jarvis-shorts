"""Find and download free photos from Wikimedia Commons (public domain / CC0 ONLY), politely.
  python3 fetch_photos.py search "snowflake macro"             -> lists usable candidates
  python3 fetch_photos.py get YYYY-MM-DD NAME "File:Title.jpg"   -> photos/YYYY-MM-DD/NAME.jpg (+ credits.json)
  python3 fetch_photos.py search "Category:Vulpes vulpes"       -> browse a Commons category (works even when search is overloaded)
If search says it is busy, it retries, then automatically browses "Category:<query>" (use the scientific or exact name).
Wikimedia rate-limits hard: this waits between requests and backs off on HTTP 429."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

UA = "JarvisShortsBot/1.0 (educational YouTube Shorts; https://github.com/spetland/jarvis-shorts)"
API = "https://commons.wikimedia.org/w/api.php"
OK_LICENSES = ("public domain", "cc0", "pd-")

CACHE = os.path.expanduser("~/.cache/jarvis/search_cache.json")

def fetch(url, tries=7):
    wait = 4
    for k in range(tries):
        time.sleep(wait)
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except urllib.error.HTTPError as e:
            ra = e.headers.get("Retry-After") if e.headers else None
            wait = min(300, int(ra) + 2) if (ra and ra.isdigit()) else min(300, 15 * 2 ** k)   # honour Retry-After, else back off
            print(f"  retry {k + 1}/{tries} in {wait}s: HTTP {e.code}", file=sys.stderr)
        except Exception as e:
            wait = min(300, 15 * 2 ** k); print(f"  retry {k + 1}/{tries} in {wait}s: {str(e)[:70]}", file=sys.stderr)
    raise SystemExit("FAILED: " + url)

def cache_load():
    try: return json.load(open(CACHE))
    except Exception: return {}

def cache_save(c):
    os.makedirs(os.path.dirname(CACHE), exist_ok=True); json.dump(c, open(CACHE, "w"))

def info(params, width=1280, tries=5):
    q = dict(action="query", format="json", prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=width, **params)
    for k in range(tries):
        r = json.loads(fetch(API + "?" + urllib.parse.urlencode(q)))
        if "error" not in r:
            return r.get("query", {}).get("pages", {}).values()
        wait = min(240, 20 * 2 ** k)          # e.g. "cirrussearch-too-busy-error": the search cluster is overloaded
        print(f"  API busy ({r['error'].get('code')}), retry {k + 1}/{tries} in {wait}s", file=sys.stderr); time.sleep(wait)
    return None                               # still busy

def usable(p):
    ii = p["imageinfo"][0]; m = ii["extmetadata"]
    lic = m.get("LicenseShortName", {}).get("value", "")
    return (any(k in lic.lower() for k in OK_LICENSES) and ii["width"] >= 1000 and ii["height"] >= 1000
            and p["title"].lower().endswith((".jpg", ".jpeg", ".png"))), lic

def artist_of(ii):
    return " ".join(re.sub("<[^>]+>", "", ii["extmetadata"].get("Artist", {}).get("value", "")).split())

if sys.argv[1] == "search":
    cache = cache_load(); query = sys.argv[2]
    pages = info(dict(generator="search", gsrnamespace=6, gsrlimit=40, gsrsearch=query), tries=3)
    if pages is None or query.lower().startswith("category:"):
        # Search overloaded (or a category was asked for): browse the category instead; it doesn't use the search cluster.
        cat = query if query.lower().startswith("category:") else "Category:" + query[:1].upper() + query[1:]
        print(f"  (browsing {cat})", file=sys.stderr)
        pages = info(dict(generator="categorymembers", gcmtitle=cat, gcmtype="file", gcmlimit=50)) or []
    for p in pages:
        ok, lic = usable(p)
        if ok:
            ii = p["imageinfo"][0]
            print(f'{p["title"]} | {ii["width"]}x{ii["height"]} | {lic}')
            if ii["width"] > 1280 and ii.get("thumburl"):   # remember it, so "get" needs no second API call
                cache[p["title"]] = dict(url=ii["thumburl"].split("?")[0], license=lic, artist=artist_of(ii), page=ii["descriptionurl"])
    cache_save(cache)
elif sys.argv[1] == "get":
    day, name, title = sys.argv[2], sys.argv[3], sys.argv[4]
    c = cache_load().get(title)
    if c:
        url, lic, artist, page = c["url"], c["license"], c["artist"], c["page"]
    else:
        p = next(iter(info(dict(titles=title))))
        ok, lic = usable(p)
        if not ok: raise SystemExit(f"NOT ALLOWED (license '{lic}' or too small): {title}")
        ii = p["imageinfo"][0]
        if ii["width"] <= 1280:  # originals are rate-limited; always use a standard thumbnail size
            p = next(iter(info(dict(titles=title), width=960))); ii = p["imageinfo"][0]
        url, artist, page = ii["thumburl"].split("?")[0], artist_of(ii), ii["descriptionurl"]
    data = fetch(url)
    if data[:3] != b"\xff\xd8\xff" and data[:4] != b"\x89PNG": raise SystemExit("not an image: " + data[:80].decode("latin1"))
    d = os.path.join("photos", day); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, name + ".jpg"); open(out, "wb").write(data)
    cred_path = os.path.join(d, "credits.json")
    cred = json.load(open(cred_path)) if os.path.exists(cred_path) else {}
    cred[name] = dict(title=title, license=lic, artist=artist, page=page)
    json.dump(cred, open(cred_path, "w"), indent=1)
    print("OK", out, lic, artist)
