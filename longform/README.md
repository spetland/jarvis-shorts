# Long videos
**Making a new film? Use `RUNBOOK.md`, `TOPICS.md` and `engine/`.** Everything below is the history of the first film (`cheetah_18_months/`), whose scripts are not used any more.

# Long videos (16:9, about 10 minutes)
First one: `cheetah_18_months` ("She Has 18 Months to Save Her Cubs"). Published Jan 1, 2027: https://www.youtube.com/watch?v=GOSij2LZDxg
- `story.py` holds the script and the shot list (`pexelsID@start,zoom,centreX,centreY;weight`). `tts.py` voices it with George, `plan.py` times shots to the voice and reports repeats, `build.py N` renders scene N, `audio.py` makes music, ambience and captions.
- The scripts expect clips in `../raw/ID.mp4`, `../meta.txt` (id, fps) and `../fr/ID.txt` (id w h duration). Clips come from `https://www.pexels.com/download/video/ID/`.
- Final audio: `volume=1.1dB,alimiter=limit=0.84`. Do not use one-pass loudnorm: it clipped.
- Look at every shot before delivery. Mute red and crop tight on feeding shots. Pexels titles can be wrong (31401334 is a person, not cheetahs).
- Buffer: `metadata.youtube.type` must be `regularVideo` (15 min maximum).

## Graphics (Landon disliked plain charts: always use real animals)
- `gfx.py NAME FRAMES SEC...` previews one graphic. Each one lives inside real footage: giant numbers stand behind a cut-out animal, 125 real cubs fade to six, lights go out over a night savanna, the run is measured on a field drawn over aerial grassland.
- `matte_clip.py NAME ID START FRAMES STEP FILTER` cuts an animal out of a clip (needs `isnet-general-use.onnx` from the rembg GitHub releases and onnxruntime). It works on clear side-on or front-on animals, and fails on lions deep in matching grass.
- Style: Anton for big type, Inter for small type, amber accent, sand gradient. Calm moves only: no bounce, zoom, flash or whoosh. Soft low tone under each reveal.
- Chapter cards carry an 18 month timeline. Calm chapters use short dissolves, the hunt uses hard cuts, and cuts snap to the ends of sentences (`plan.py`).
