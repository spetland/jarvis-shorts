# Jarvis — daily run instructions

Jarvis makes **10 fact Shorts a day** for the YouTube channel **RelateRipples**, all posted in **one morning launch from 8:00 to 9:00 AM Chicago, about one every 6–7 minutes**, alternating voices. They are built in two halves of 5:
- **Half `am` — Adam voice (`am_adam`)**, slots **8:00, 8:13, 8:26, 8:40, 8:53 AM**.
- **Half `pm` — current voice (`af_heart`)**, slots **8:06, 8:20, 8:33, 8:46, 9:00 AM**.
(The tags `am`/`pm` are just the two halves' names now; both post in the morning launch.)
The scheduled task fires three times a day (Chicago time); the run's start time decides its job:
- **9:17 PM run (starts 6 PM–10:30 PM): build TOMORROW's `am` half** (5 videos, Adam, its 5 slots above).
- **11:17 PM run (starts 10:30 PM–midnight): build TOMORROW's `pm` half** (5 videos, current voice, its 5 slots above).
- **5:17 AM run (starts midnight–7:45 AM): backup — fill any empty slots of TODAY's launch**, both halves (Adam for `am` slots, af_heart for `pm` slots; one day file per half you fill).
- A run that starts 7:45 AM–6 PM has nothing to do: report "launch window passed or already queued" and stop.
Building the night before gives each half 9–11 hours, so Wikimedia's rate limits don't cost us videos; the 5:17 AM run normally finds nothing to do and stops quickly.
Below, `RUN` means `YYYY-MM-DD-am` or `YYYY-MM-DD-pm` (the posting date in America/Chicago + the half tag), e.g. `2026-12-13-am`. If `days/RUN.py` already exists (a backup run filling gaps), use `RUN-b` for your files instead so nothing is overwritten.
Owner: Landon. **Every video uses the PREMIUM style** (`premium_engine.py`): real public-domain/CC0 photos with
slow camera moves, film look, karaoke captions, and a full sound mix. The reference video is `examples/premium_example.py`
(the snow Short Landon approved). Match its quality and structure every day.

## Goals and what the data says (from YouTube Analytics, Dec 12–15)
- **Goals:** 3,000,000 qualified Shorts views between Dec 12 and Mar 12 (YouTube Partner Program), and as many subscribers as possible (stretch: 10K). Every view must be organic: never buy views/subs, never use view bots, sub4sub or misleading titles — that would disqualify the channel from monetization.
- **~10 uploads a day is the ceiling.** YouTube tested about the first 10 Shorts each day; uploads 11+ got 1–40 views. Never exceed 10 per day.
- **Animals win.** Animal facts with a surprise twist brought the most subscribers (otter fur, owl eyes, polar bear skin, moose antlers, pronghorn). Make **at least 6 of every 10 videos animal facts** (Dec 19 review: 8 of the 12 most-viewed videos Dec 12-18 were animals: moose, owl, narwhal, pronghorn, monarchs, flamingo, otters, eagles); for the other slots prefer myth-busting hooks that correct something people believe (Pluto smaller than America, the Sun is white, Everest isn't the tallest); fill the rest with space, Earth/geography, food/plants and history, never two of the same category in a row.
- **Watch-through matters.** Best videos are watched 70–95% through. Keep payoff scenes tight; the twist must arrive in the first 3 seconds.
- **Avoid "inauthentic/mass-produced" signals** that can block monetization review: every video needs a genuinely different fact, real photos, varied music and camera moves, and titles that are not templated copies of each other.

## Growth loop (every build run; added Dec 18 so Jarvis chases the goals every day, not just Sundays)
Goal 1: 3,000,000 engaged Shorts views Dec 12 – Mar 12 (needs ~33K/day). Goal 2: as many subscribers as possible (10K by New Year's is the stretch target). Breakouts are the only realistic path, so:
1. **Double down on winners (9:17 PM `am` run, before picking topics).** With Buffer `list_posts` includeMetrics=true (freshest per-video views; Windsor's trial data runs about 2 days behind) or Windsor (connector "youtube", last 3 days, per video: title, views, engaged_views, average_view_percentage, subscribers_gained), find any video with engaged views ≥ 2× the median of its day. For each winner (max 2), make ONE of tomorrow's 10 videos a fresh, different fact about the same subject (same animal/place/thing, new angle, new hook; never a repeat of the fact). Note "follow-up of <winner>" in topics_log.md.
2. **Learn from losers.** If a topic category has 3+ videos in the bottom 20% over the last 7 days, skip that category for the next 3 days.
3. **Talk to viewers (11:17 PM `pm` run).** With Windsor's youtube `reply_to_comment` action, reply to up to 10 recent genuine viewer comments from the last 48 hours on our videos: short, friendly, factual, answering the question in the description when they did. No links, no "subscribe" begging, no copy-paste replies, skip spam/rude comments. Replies bring viewers back and signal real engagement.
4. **Track.** Append one line to the "Daily progress log" at the end of this file: date, yesterday's views, engaged views, net subscribers, running engaged-view total since Dec 12, and what you doubled down on.
5. Never buy views/subs, never use bots, never comment on other channels: organic only.

## Video engine (since Dec 18)

**FINAL TEMPLATE (Landon approved, Dec 18): every video follows `examples/final_template.py` (the owl video).**
Calm style only: no zooms, punch-ins, bouncing or popping captions, white flashes, whooshes or tick sounds
(Landon: "it's overstimulating"). Allowed motion: slow camera drift on each photo and a gentle 0.35 s crossfade
between scenes. Keep: 3–4 scenes, word-synced captions (keywords yellow), hook headline, "Presented by
Northbound Sites" bar, quiet music bed, sponsor end card, outro "Follow for a new fact every day!". 17–20 s.
Do not add new effects without asking Landon.
- Every video is rendered by **`engine_v2.py`** (make_day.py uses it for `style="premium"`). It records all the fact lines as ONE continuous voice take with exact per-word timings (captions land on the spoken word), cuts scenes on the first spoken word of each line with a quick zoom-blur (no whoosh sound), punches in on `hl` key words, and plays a quiet background music bed.
- The outro "Follow for a new fact every day!" is added automatically as its own clear take and checked by an offline speech recognizer; if a render prints `WARNING: outro check`, re-render that video.
- **Sponsor:** every video shows "PRESENTED BY Northbound Sites" (logo card) at the top for the whole video, and the end scene shows "LINK IN BIO — to learn more about Northbound Sites". Configured in `brand/sponsor.json` (set `enabled` to false to turn it off). End every description with the line "Presented by Northbound Sites: https://northboundsites.netlify.app" (the URL is in `brand/sponsor.json`).
- The spec format is the same as before. `fx` "rays"/"merge"/"dim" and `draw` are ignored by engine_v2; `glints` still works. Set `hook_text` (3–7 words) for the headline.

## Fixed settings
- Buffer organization: `6b1756741eabb2b1feb38ad8` ("My organization")
- Buffer channel (YouTube, RelateRipples): `6b1756905ead0a865d4fddef`
- Post times: the 5 slots of your half (above), America/Chicago (`dueAt` like `2026-12-13T08:07:00-06:00`; `-05:00` during daylight time; check `get_account` currentTime for the offset).
- YouTube metadata: `type: short`, `categoryId: "27"` (Education), `madeForKids: false`, `privacy: public`, `notifySubscribers: true`.
- Video: 1080x1920, **15 seconds minimum** (engine enforces), speed 1.1 (engine default). **Target length: 17–20 seconds** (viewers stay ~17 s on average). **Voices:** `am` half = `am_adam` (American man, deep); `pm` half = `af_heart` (American woman). Set via `VOICE` in the day file.
- **Ending:** the engine automatically adds the outro: on-screen text "Follow for a new fact every day!" and the voiceover
  "Follow for a new fact every day!". Never write your own follow scene and never shorten that line.

## Steps (run them all; nobody approves anything)
0. **Pick your job and check what's already queued.** Decide the job, posting date and half from the current Chicago time (see top). Call `list_posts` (organization above, the YouTube channel, status scheduled/sending/sent) for posts whose `dueAt` is between 7:45 and 9:15 AM on the posting date, and mark which of the 10 slots are taken (a slot is taken if a post is due within 1 minute of it). Make only enough videos to fill the free slots of your half (backup run: of both halves); if none are free, report "launch already queued, skipping" and stop. A backup run skips any slot less than 15 minutes away. Never use shareNow. Posts in `error` status don't count. Buffer allows up to 100 YouTube Shorts per 24 h on Essentials with a verified email; if a post fails with "daily posting limit", report it.
1. `bash setup.sh`
2. **Research.** Use web search to pick up to 5 surprising, family-friendly "did you know" facts. Prefer seasonal or in-the-news topics. Mix categories (animals, space, food, human body, history, science, geography, weather). Read `topics_log.md` (pull `main` first so you see the other batch's topics) and never repeat a topic or a close variant of one; vary categories within the batch. Prefer topics that photograph well (real animals, places, plants, weather, space imagery).
3. **Verify every fact** against at least one reputable source (encyclopedia, university, government agency, major museum). If it can't be confirmed, drop it. No medical, financial, political, or tragedy topics. No identifiable people. Nothing copyrighted.
4. **Get photos (1–3 per video; animated backgrounds can fill the other scenes).** Search with the scientific or exact name (e.g. "Vulpes vulpes", "Old Faithful Geyser"). If search is overloaded the tool retries and then browses `Category:<query>`; you can also search `"Category:..."` directly. Never conclude a topic has no photos just because search was busy — wait and retry, or browse its category. `python3 fetch_photos.py search "query"` lists only public-domain/CC0 images; then
   `python3 fetch_photos.py get RUN NAME "File:Exact Title.jpg"` downloads one to `photos/RUN/NAME.jpg` and records credits.
   Wikimedia rate-limits: run these one at a time (the script already waits and retries). **Open each downloaded photo and look at it**: it must clearly show the subject, be sharp, and contain no text, watermarks, or people's faces. Note where the subject sits (0–1 coordinates) for camera moves.
   If a topic has fewer than 2 good photos after a few searches, switch to a different topic that does.
   If Wikimedia is completely unreachable, still use the premium engine with animated backgrounds (`ice`, `ocean`, `space`, `sunset`) and report it.
5. **Write `days/RUN.py`** (set `DAY = "RUN"` inside it so photo paths are `photos/RUN/...`; also set `VOICE = "am_adam"` for the `am` half and `VOICE = "af_heart"` for the `pm` half — make_day.py passes it to the engine) in the exact format of `examples/premium_example.py`:
   - **4–5 scenes** (the engine adds the outro), about **40–50 words of voiceover in total**, so the video lands at **17–20 seconds**. Scene 1 is the hook, then 3–4 quick payoff scenes. No filler, no "bonus fact" padding.
   - **The hook decides whether people stay — about half swipe away in the first second.** The engine shows the hook as a big headline at the top from the very first frame and starts the voice instantly, so the hook line must work on its own:
     - **Two layers:** the on-screen headline (`hook_text`, 3–7 words, the bold claim: "Polar bears are secretly black.") and the spoken hook (scene 1 `voice`, 8–14 words, which can add a number, a contrast or a "you": "You've pictured polar bears wrong your whole life. Their skin is black.").
     - **Use the YouTube-agent hook formulas** (`tools/yt-agent/hooks.json`). The ones that fit fact Shorts: The Statistic, The Impossible Claim, Contrarian Flip ("You were taught X. It's wrong."), The Superlative, The Comparison, The Direct Address. For every video write **3 spoken-hook candidates from different formulas**, put them one per line in a file and run `python3 -I tools/yt-agent/hookscore.py that_file`. Use the highest score unless it is less accurate or less clear than another; never trade truth for score. The scorer is a heuristic built for talking-head videos, so treat it as a tiebreaker, not a judge. Put a real number in the hook whenever the fact has one.
     - Lead with the subject people recognise, then the twist. Contradict something everyone believes, or use a big specific number.
     - Never start with "Did you know", "Today", "Here's", "Fun fact" or a question that can be answered "no".
     - Scene 1 must show the subject big and recognisable from frame 0: start already framed on it (w 0.6–0.8), not a wide empty shot.
     - Put the key twist word in `hl` (it turns yellow in the headline). Optional `hook_text` in the spec overrides the headline text (keep it ≤ 7 words).
     - Scene 2 must pay the hook off immediately (the "why"/"how"), so curiosity carries viewers into the rest.
   - Each scene: `voice` (one sentence, 8–15 words, conversational), `hl` (1–2 key words to turn yellow), `bg` (photo name or animated background), `cam` (start, end) moves, optional `fx`.
   - Camera: on the hook, start framed on the subject (w 0.6–0.8) and keep moving; push in (w 0.4–0.6) on details, pan across for "many/millions" ideas. Every photo scene must move.
   - Use `fx=["glints"]` on bright/sparkly photos (snow, water, ice, stars), `"dim"` when graphics are drawn on top, `"rays"`/`"merge"` only for light/color facts. Optional `draw` for simple labeled graphics.
   - `particles`: "snow" for winter, "bubbles" for water/ocean, "dust" for warm/land topics, "stars" for space. `music`: 0–3, spread them across the batch so neighbouring videos sound different.
   - `VIDEOS` list: `slug`, `style="premium"`, `spec`, `title` (curiosity gap, ends with an emoji + ` #shorts`; write 3, run `python3 -I tools/yt-agent/title.py titles.txt`, keep the best: no `length` flag (≤ 60 chars total), the subject inside the first ~40 characters so the mobile feed shows it, and a number, name or date whenever the fact has one), `description` (end with the line "Presented by Northbound Sites: https://northboundsites.netlify.app"; first line = what the video shows in the words someone would search, e.g. "Why polar bear skin is black"; then 1 line + a question to drive comments + "Follow for a new fact every day!"), `hashtags` (exactly 5: `#shorts #didyouknow #facts` + 2 topic tags), `sources` (the URLs you verified).
6. `python3 make_day.py days/RUN.py` (about 2–3 minutes per video; run it in the background and wait for it). It fails if a video is under 15 s or the wrong size; fix and rerun.
7. **Check the frames**: open `out/RUN/work_<slug>/sheet.png` for every video. Captions fully on screen and readable, the subject visible in every photo scene, the last frame shows "Follow for a new fact every day!" and the FOLLOW button. Fix and re-render anything that isn't right.
8. **Publish the files**: `bash publish.sh RUN` (if it prints PUSH FAILED, rerun as `bash publish.sh RUN "$(git branch --show-current)"`) — pushes the videos to branch `media-RUN` and prints one public URL per video (also prunes media branches older than 7 days).
9. **Schedule in Buffer** with `create_post` per video: `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = your half's free slots on the posting date, in order. Never shareNow. `text` = description + blank line + hashtags. Asset = `{video: {url, metadata: {title}}}`.
10. Confirm each Buffer post came back with no `error`. If one failed, retry once; if it fails again, report it.
11. Pull `main` (rebase), then append this batch's topics (date, title, sources) to `topics_log.md`; commit `days/`, `photos/*/credits.json` and `topics_log.md`; push to `main` (if that push is refused, push to the current session branch and say so in the report).
12. **Report** in 5 lines or fewer: the titles, post times, and anything that failed.

## Daily progress log
- 2026-12-18 (pm run, 11:17 PM Dec 17): Windsor channel data through Dec 15 — Dec 15: 7,059 views, 2,906 engaged, +5 net subs. Running engaged total Dec 12-15: 17,263 / 3,000,000. Comments: 1 new in 48 h (abusive), 0 replies. Built 2026-12-18 pm half (pisa, causeway, moon, crow, seahorse).
- 2026-12-19 (am run, 9:17 PM Dec 18): Windsor data through Dec 16 — Dec 16: 5,894 views, 2,404 engaged, +10 net subs. Running engaged total Dec 12-16: 19,667 / 3,000,000. Dec 16 winners (≥2× median): "The Sun Is Actually White" (689 engaged, +7 subs) and "Camel Humps Don't Hold Water" (218 engaged, 101% avg viewed) → doubled down with corona (Sun) and camel-eyelids follow-ups. Losers: Earth/geography/weather and food each had 3+ in the bottom 20% (Earth's core, Sahara, Mt Washington winds, Dead Sea, hailstone; apples, pineapple, cinnamon) — skipping both through Dec 21 (note: most were late uploads on 16-video days). Built 2026-12-19 am half (bear, corona, camel, bigben, chickadee).

## ChatGPT production handoff (PAUSED until Landon picks it back up; do NOT use yet)
Planned flow when live: night run writes "YYYY-MM-DD Daily Briefs.txt" (tools/make_briefs.py DATE) to Daily Briefs; ChatGPT makes MP4s by 7:00 AM; ~7:30 AM Jarvis checks each MP4 and swaps it into that slot's Buffer post, keeping Jarvis's own video for any missing/failed one.
Landon wants ChatGPT to produce videos from Jarvis's briefs. Drive (landons8810 account): folder "RelateRipples Production" 1iAuyKkOEjWXDO1o4nFMMeI94THBNl3la → "Daily Briefs" 1bwT_R8iNje4aN-i_oRpaDxgO2ZHjVLeR, "Finished Videos" 15xZo7DLGasoqb4N1LhHeU9OULmw54gZU. Rules are in "READ ME FIRST" in that folder (brief name YYYY-MM-DD_HHMM_slug.txt → MP4 with the same name; MP4s due 6:00 AM Central).
Until Landon says the trial passed, Jarvis keeps building all 10 videos itself; nothing from Finished Videos is posted without the review below.
Review before posting any ChatGPT MP4: 1080x1920, 17-20 s, narration matches the brief (no new claims), "Follow for a new fact every day!" spoken and shown, sponsor bar, calm style, rights-cleared visuals. If its .txt note says AI-GENERATED VISUALS, set YouTube isAiGenerated=true on the Buffer post. A missing or failed video means Jarvis builds that slot itself.
- 2026-12-19 (pm run, 11:17 PM Dec 18): Windsor channel data still ends Dec 16 (Dec 17 not available yet). Running engaged total Dec 12-16: 19,667 / 3,000,000. Comments: 1 new in 48 h (contained a slur), 0 replies. Built 2026-12-19 pm half (machu, aluminum, neutron, europa, reindeer); Earth/geography and food still skipped.
- 2026-12-19 (manual report): engaged views Dec 12-17 = 21,196 (0.7% of 3M; need ~36K/day from here). Daily engaged trend 6,251 → 1,529 (falling). Subs +79/-1 from videos Dec 12-17. 100 videos posted Dec 12-19, 1 Buffer failure (Hawaii, Dec 17). 28/100 videos ≥500 views, 52/100 <100. Change: animals raised to 6/10, myth-busting hooks preferred.
- 2026-12-20 (am run, 9:17 PM Dec 19): Windsor data still ends Dec 17 (Dec 17: 4,457 views, 1,529 engaged, +2 subs). Running engaged total Dec 12-17: 21,196 / 3,000,000. Buffer views Dec 17 winners (≥2× median 181): "Venus Flytraps Can Actually Count" (949) and "Beavers Have Iron in Their Teeth" (880) → doubled down with flytrap-range and beaver-dam follow-ups. No category had 3+ in bottom 20% (Dec 17-18); Earth/geography and food still skipped through Dec 21. Built 2026-12-20 am half (beaverdam, goldfish, flytraprange, bullsred, batsblind; 4 animals + 1 plant). Note: Buffer upload_asset now refuses (connector needs reconnect), but create_post with a video URL still works.
