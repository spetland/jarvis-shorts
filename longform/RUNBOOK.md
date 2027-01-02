# One film a day: how to make it
Landon, Jan 2 2027: a film like the cheetah one **every day, public**, about a **different animal or niche every time**, with editing **as good or better every time**, a thumbnail that **pulls at the heartstrings**, and an opening that is **a real hook**.
Model to copy: `films/elephant_drought.py` (every feature is used there). Work in `engine/`, always with `FILM=<slug>` set. Heavy files go to `work/<slug>/` (never committed).

## Rules that decide whether it gets posted
1. **One film per day.** First check the channel (Windsor `get_data`, and Buffer `list_posts`) for a long film already published or queued today. If there is one, stop.
2. **Different every day.** Take the next line of TOPICS.md that isn't marked done. Never the same animal within 30 days. Never the same opening sentence, title shape or thumbnail layout two days running. YouTube does not pay for mass-produced, near-identical videos: each film needs its own true story, its own structure and its own chapter names.
3. **A true story, not a list of facts.** One real study, place, event or named animal; something at stake; a turn; an ending. Every number comes from a paper, agency or museum page you opened today. Write sources in META["facts"]. Say "scientists think" when they only think it. If the key fact can't be confirmed, choose another topic.
4. **If anything fails a check, or the film is weaker than the last one: don't post it.** Skip the day and say so. Never post a partial film.
5. No identifiable people, no gore, no chained or performing animals. Clips from Pexels only. Check the species by eye.

## The hook (first 30 seconds)
- First sentence: 14 words at most, said over the most emotional close shot of the baby, from frame one. No logo, no greeting, no fade in, no "in this video".
- Then, in order: what is at stake, the impossible choice, a surprising fact that seems to make no sense, and the question the film will answer. Title card at 25 to 40 seconds. `check.py plan` fails if it's later than 45.
- Put "HOOK|few words" on the first two beats. Cut every 2 to 4 seconds in the hook. Don't give the answer away.
- Open a new question at the end of every chapter. The biggest answer comes after the 60% mark.

## The thumbnail
- One baby animal, big face, eyes visible, looking vulnerable; an adult touching it, or a dark threat behind it. Warm light on the baby, dark around it.
- 2 to 4 huge words, true and said in the film ("1 IN 5 DIED"). Nothing in the bottom right corner (the video length covers it).
- A real heartbreaking frame (`full=True`) usually beats a cut-out. Make two, look at both at phone size (`sh/thumb_check.jpg`), keep the better one.

## The edit
- 8 to 11 minutes, 60 to 75 beats, 110 to 140 shots, 8 to 12 graphics of at least 5 different kinds (see the list at the top of `gfx.py`), a chapter card every minute or so with its own timeline.
- Real animals in every graphic. Write a setting as "@words" and it happens exactly when those words are spoken.
- Calm moves only: no bounce, zoom, flash or whoosh. Quiet music that changes mood by chapter (MOODS). Let the saddest line breathe (`pause` 1 to 2 seconds, fx="quiet").
- The picture must show what the words say. No clip longer than 8 seconds; a clip used twice must show a different moment.
- End with a question people want to answer, over a calm shot, 9 seconds, "END".

## Colour and movement (Landon, Jan 2: "use different colors in editing and do a better job editing")
- Give every chapter its own look with `LOOKS` (16 ready in `engine/looks.py`; add new ones). The colours must tell the story: in the elephant film colour drains away as the drought gets worse, the past is old wide film with black bars, and colour floods back with the rain (`fx="look:emerald bloom:1.2"`).
- Use a different set of looks from the last three films. Write the set used next to the topic in TOPICS.md.
- Chapters join with three colour bands. Use `ov="WORDS|phrase from the line"` 8 to 12 times on the strongest lines: each word lands as it is spoken and the last one is in the chapter colour. Never on a line that already has a graphic.
- Use at least two `strip` split screens (shots that slide on one by one, in step with the words).
- Every film must add or improve one thing in the edit that no earlier film had. Write it under "What we learned".

## Steps
1. `bash setup.sh`
2. Research: open the sources, write down each fact with its link.
3. Footage: `mcp__TinyFish__fetch_content` on up to 10 `https://www.pexels.com/search/videos/<words>/` pages with links on; `python3 clips.py ids FILE` lists them; `clips.py get ID...` (70 to 110 clips, in the background); `clips.py sheet NAME ID...`. **Look at every sheet** and note species, best seconds and where the face is.
4. Write `films/<slug>.py`. Then `for k in 0 1 2 3; do python3 voice.py $k 4 & done; wait` and `python3 check.py plan`. Fix every line it prints.
5. `python3 gfx.py NAME FRAMES sec sec` for every graphic. Look at each: words clear of faces, no cut-off text, clean cut-outs.
6. `nohup python3 render.py > ../work/render.log 2>&1 &` (about 25 minutes). Meanwhile `python3 audio.py`, `python3 thumb.py`, `python3 post.py`.
7. `python3 sheet.py` and **look at every page**: wrong species, people, covered faces, watermarks, dark or doubled shots, pictures that don't match the words. Fix and run render again (only changed beats are redone).
8. `nohup python3 encode.py > ../work/encode.log 2>&1 &`, then `python3 check.py film ../work/<slug>/up/film_upload.mp4`. It must say PASS.
9. Publish (below). Then mark the topic done in TOPICS.md with the date and link, commit `films/<slug>.py`, `TOPICS.md` and any engine fix, and push to main.
Run long jobs in the background and split them; the computer has 4 cores.

## Publishing (tested)
1. `bash host.sh <slug> <YYYY-MM-DD>` prints two public links (video and thumbnail).
2. Buffer `create_post`: channel 6b1756905ead0a865d4fddef, schedulingType automatic, mode customScheduled, dueAt about 5 minutes ahead (America/Chicago), text = description from `up/youtube.json`, asset `{"video":{"url":LINK,"metadata":{"title":TITLE}}}` (if refused: `upload_asset` with the url, then `{"video":{"id":ID}}`), metadata.youtube: type regularVideo, title, categoryId "15", madeForKids false, notifySubscribers true, **privacy private**.
3. `get_post` until status is sent. `externalLink` holds the YouTube id.
4. Windsor `execute_action` (connector youtube, account 221199): `update_video_thumbnail` with the thumbnail link, then `update_video_details` with the tags and languages "en".
5. Wait 30 minutes so the HD version is ready, then `update_video_details` with `privacy_status: public`. Check with `get_data` or by opening the watch page that it is public.
6. If a step fails, leave the video private and report it. Never upload the same film twice: look for it first.
Aim to be public between 4 and 7 PM America/Chicago.

## Report (6 lines at most)
Title and link, animal, length, how the last three films did (views, average percentage watched), what failed, and the comment for Landon to pin.
Every Sunday: compare the films' click rate and watch time. Keep what worked, write one change under "What we learned".

## What we learned
- Film 2 (elephants): the final check caught a graphic that sat still, a landscape too calm to look alive, and sound that was too loud. Keep something moving in every graphic.
- Look at the drone shots up close: the species must be clear at phone size.
- The sunset clip was used eight times in the first cut. Any one clip: four times at most.
- A bright colour that fills the screen feels like a flash. The covering band between chapters is dark.
- If the session restarts, check Buffer and the channel before posting again. Nothing is lost: renders are kept in `work/`.
