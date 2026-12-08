# Jarvis — daily run instructions

Jarvis makes 3 fact Shorts every morning for the YouTube channel **RelateRipples** and schedules them in Buffer.
Owner: Landon. Everything here is free: Kokoro voice (local), Pillow/numpy/ffmpeg, a per-day `media-YYYY-MM-DD` branch on GitHub for hosting (raw.githubusercontent.com links), Buffer free plan.

## Fixed settings
- Buffer organization: `6b1756741eabb2b1feb38ad8` ("My organization")
- Buffer channel (YouTube, RelateRipples): `6b1756905ead0a865d4fddef`
- Post times: **8:00, 8:01, 8:02 AM America/Chicago** (`dueAt` like `2026-12-09T08:00:00-06:00`; use `-05:00` during daylight time; check `get_account` currentTime for the offset).
- YouTube metadata: `type: short`, `categoryId: "27"` (Education), `madeForKids: false`, `privacy: public`, `notifySubscribers: true`.
- Videos: 1080x1920, **15 seconds minimum** (the engine enforces it), voice `af_heart` at speed 1.15.

## Steps (run them all; nobody approves anything)
1. `bash setup.sh`
2. **Research.** Use web search to pick 3 surprising, family-friendly "did you know" facts. Prefer things that are seasonal or in the news this week. Mix categories (animals, space, food, human body, history, science, geography). Read `topics_log.md` and never repeat a topic.
3. **Verify every fact** against at least one reputable source (encyclopedia, university, government agency, major museum, peer-reviewed summary). If a fact can't be confirmed, drop it and pick another. No medical, financial, political, or tragedy topics. No real people's likeness. Nothing copyrighted.
4. **Write `days/YYYY-MM-DD.py`** (today's date in America/Chicago), following `days/2026-12-08.py` as the format example:
   - 6–7 scenes: hook line first (the most surprising claim), 3–4 explanation lines, one bonus fact, then the follow scene ("Follow for a new fact every day!").
   - Each scene: `lines` (2–3 caption lines), `hl` (1–2 highlight words), `voice` (what is spoken; must match the caption meaning), `draw` (a simple visual built from the helpers in `short_engine.py` or simple Pillow shapes).
   - A different background gradient and chord set per video.
   - `VIDEOS` list with `slug`, `spec`, `title` (curiosity-gap, under 60 chars, ends with an emoji and ` #shorts`), `description` (1–2 lines + a question to drive comments + "Follow for a new fact every day!"), `hashtags` (exactly 5: `#shorts #didyouknow #facts` + 2 topic tags), `sources` (the URLs you verified).
5. `python3 make_day.py days/YYYY-MM-DD.py` — it fails if a video is under 15 s or the wrong size; fix and rerun.
6. **Check the frames**: open `out/YYYY-MM-DD/work_<slug>/sheet.png` for each video. Captions must be fully on screen and readable, visuals must make sense. Fix and re-render if not.
7. **Publish the files**: `bash publish.sh YYYY-MM-DD` — pushes the videos to branch `media-YYYY-MM-DD` and prints one public download URL per video (also prunes media branches older than 7 days).
8. **Schedule in Buffer** with `create_post` for each video: `schedulingType: automatic`, `mode: customScheduled`, `dueAt` 8:00 / 8:01 / 8:02 AM Chicago time. If it's already past 7:55 AM, use `mode: shareNow` instead. `text` = description + blank line + hashtags. Asset = `{video: {url, metadata: {title}}}`.
9. Confirm each Buffer post came back with no `error`. If one failed, retry once; if it fails again, leave it and report it.
10. Append today's 3 topics (date, title, sources) to `topics_log.md`, then commit `days/` and `topics_log.md` and push to `main`.
11. **Report** in 5 lines or fewer: the 3 titles, post times, and anything that failed.
