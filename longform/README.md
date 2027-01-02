# Long videos (16:9, about 10 minutes)
First one: `cheetah_18_months` ("She Has 18 Months to Save Her Cubs"). Not posted until Landon says so.
- `story.py` holds the script and the shot list (`pexelsID@start,zoom,centreX,centreY;weight`). `tts.py` voices it with George, `plan.py` times shots to the voice and reports repeats, `build.py N` renders scene N, `audio.py` makes music, ambience and captions.
- The scripts expect clips in `../raw/ID.mp4`, `../meta.txt` (id, fps) and `../fr/ID.txt` (id w h duration). Clips come from `https://www.pexels.com/download/video/ID/`.
- Final audio: `volume=1.1dB,alimiter=limit=0.84`. Do not use one-pass loudnorm: it clipped.
- Look at every shot before delivery. Mute red and crop tight on feeding shots. Pexels titles can be wrong (31401334 is a person, not cheetahs).
- Buffer: `metadata.youtube.type` must be `regularVideo` (15 min maximum).
