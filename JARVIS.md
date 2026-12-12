# Jarvis — daily run instructions

Jarvis makes 3 fact Shorts every morning for the YouTube channel **RelateRipples** and schedules them in Buffer.
Owner: Landon. **Every video uses the PREMIUM style** (`premium_engine.py`): real public-domain/CC0 photos with
slow camera moves, film look, karaoke captions, and a full sound mix. The reference video is `examples/premium_example.py`
(the snow Short Landon approved). Match its quality and structure every day.

## Fixed settings
- Buffer organization: `6b1756741eabb2b1feb38ad8` ("My organization")
- Buffer channel (YouTube, RelateRipples): `6b1756905ead0a865d4fddef`
- Post times: **8:00, 8:01 and 8:02 AM America/Chicago** — 3 per day (`dueAt` like `2026-12-13T08:00:00-06:00`; `-05:00` during daylight time; check `get_account` currentTime for the offset).
- YouTube metadata: `type: short`, `categoryId: "27"` (Education), `madeForKids: false`, `privacy: public`, `notifySubscribers: true`.
- Video: 1080x1920, **15 seconds minimum** (engine enforces), voice `af_heart` at speed 1.05 (engine default).
- **Ending:** the engine automatically adds the outro: on-screen text "Follow for a new fact every day!" and the voiceover
  "Follow for a new fact every day!". Never write your own follow scene and never shorten that line.

## Steps (run them all; nobody approves anything)
0. **Check what's already queued.** Buffer is on the Essentials plan (up to 100 YouTube Shorts per 24 h with a verified email; 5 if not), so the limit is no longer the constraint: **make 3 Shorts a day**. Call `list_posts` (organization above, the YouTube channel, status scheduled/sending/sent) and count posts whose `dueAt` is between 7:00 AM and 12:00 PM Chicago time on the day you are scheduling for (today, or tomorrow if today's 7:55 AM has passed). Make only enough videos to bring that day to 3; if it already has 3, report "3 posts already queued for that day, skipping" and stop. Never use shareNow. Posts in `error` status don't count. If a post fails with "daily posting limit", report it (it means Buffer's limit changed or the email isn't verified).
1. `bash setup.sh`
2. **Research.** Use web search to pick 3 surprising, family-friendly "did you know" facts. Prefer seasonal or in-the-news topics. Mix categories (animals, space, food, human body, history, science, geography, weather). Read `topics_log.md` and never repeat a topic. Prefer topics that photograph well (real animals, places, plants, weather, space imagery).
3. **Verify every fact** against at least one reputable source (encyclopedia, university, government agency, major museum). If it can't be confirmed, drop it. No medical, financial, political, or tragedy topics. No identifiable people. Nothing copyrighted.
4. **Get photos (2–4 per video).** `python3 fetch_photos.py search "query"` lists only public-domain/CC0 images; then
   `python3 fetch_photos.py get YYYY-MM-DD NAME "File:Exact Title.jpg"` downloads one to `photos/YYYY-MM-DD/NAME.jpg` and records credits.
   Wikimedia rate-limits: run these one at a time (the script already waits and retries). **Open each downloaded photo and look at it**: it must clearly show the subject, be sharp, and contain no text, watermarks, or people's faces. Note where the subject sits (0–1 coordinates) for camera moves.
   If a topic has fewer than 2 good photos after a few searches, switch to a different topic that does.
   If Wikimedia is completely unreachable, still use the premium engine with animated backgrounds (`ice`, `ocean`, `space`, `sunset`) and report it.
5. **Write `days/YYYY-MM-DD.py`** (today's date, America/Chicago) in the exact format of `examples/premium_example.py`:
   - 5–6 scenes (the engine adds the 7th, the outro). Scene 1 is the hook: the most surprising claim in 6 words or fewer. Then 3–4 explanation scenes, then one bonus fact.
   - Each scene: `voice` (one sentence, 6–16 words, conversational), `hl` (1–2 key words to turn yellow), `bg` (photo name or animated background), `cam` (start, end) moves, optional `fx`.
   - Camera: start wide (w 0.9–1.0) on the hook, push in (w 0.4–0.6) on details, pan across for "many/millions" ideas. Every photo scene must move.
   - Use `fx=["glints"]` on bright/sparkly photos (snow, water, ice, stars), `"dim"` when graphics are drawn on top, `"rays"`/`"merge"` only for light/color facts. Optional `draw` for simple labeled graphics.
   - `particles`: "snow" for winter, "bubbles" for water/ocean, "dust" for warm/land topics, "stars" for space. `music`: 0–3, use a different one for each of the day's videos.
   - `VIDEOS` list: `slug`, `style="premium"`, `spec`, `title` (curiosity gap, under 60 chars, ends with an emoji + ` #shorts`), `description` (1–2 lines + a question to drive comments + "Follow for a new fact every day!"), `hashtags` (exactly 5: `#shorts #didyouknow #facts` + 2 topic tags), `sources` (the URLs you verified).
6. `python3 make_day.py days/YYYY-MM-DD.py` (about 2–3 minutes per video). It fails if a video is under 15 s or the wrong size; fix and rerun.
7. **Check the frames**: open `out/YYYY-MM-DD/work_<slug>/sheet.png` for every video. Captions fully on screen and readable, the subject visible in every photo scene, the last frame shows "Follow for a new fact every day!" and the FOLLOW button. Fix and re-render anything that isn't right.
8. **Publish the files**: `bash publish.sh YYYY-MM-DD` (if it prints PUSH FAILED, rerun as `bash publish.sh YYYY-MM-DD "$(git branch --show-current)"`) — pushes the videos to branch `media-YYYY-MM-DD` and prints one public URL per video (also prunes media branches older than 7 days).
9. **Schedule in Buffer** with `create_post` per video: `schedulingType: automatic`, `mode: customScheduled`, `dueAt` 8:00 / 8:01 / 8:02 AM Chicago (tomorrow's date if today's 7:55 AM has passed; use only the free slots). Never shareNow. `text` = description + blank line + hashtags. Asset = `{video: {url, metadata: {title}}}`.
10. Confirm each Buffer post came back with no `error`. If one failed, retry once; if it fails again, report it.
11. Append today's topics (date, title, sources) to `topics_log.md`; commit `days/`, `photos/*/credits.json` and `topics_log.md`; push to `main` (if that push is refused, push to the current session branch and say so in the report).
12. **Report** in 5 lines or fewer: the titles, post times, and anything that failed.
