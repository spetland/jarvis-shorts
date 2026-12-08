"""FORMAT EXAMPLE for a premium day file (this is the snow Short Landon approved).
Copy this structure into days/YYYY-MM-DD.py. Photos come from fetch_photos.py (public domain / CC0 only).
Do NOT add a follow/outro scene: the engine adds "Follow for a new fact every day!" automatically."""
import os
DAY = "2026-12-08"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

SNOW = dict(
    photos={"flake": P("flake")},
    music=0, particles="snow",
    scenes=[
        dict(voice="Snow isn't actually white.", hl={"WHITE"},
             bg="flake", cam=((0.5, 0.5, 1.0), (0.51, 0.505, 0.85)), fx=["glints"]),
        dict(voice="Every single snowflake is made of clear, see-through ice.", hl={"CLEAR", "SEE-THROUGH"},
             bg="flake", cam=((0.48, 0.52, 0.78), (0.541, 0.487, 0.41)), fx=["glints"]),
        dict(voice="But snow is millions of tiny crystals piled together.", hl={"MILLIONS"},
             bg="flake", cam=((0.27, 0.54, 0.66), (0.365, 0.56, 0.78)), fx=["glints"]),
        dict(voice="Light bounces off every surface, scattering every color of the rainbow.", hl={"EVERY", "RAINBOW"},
             bg="flake", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.95)), fx=["rays"]),
        dict(voice="Mixed back together, all those colors look white to your eyes.", hl={"WHITE"},
             bg="flake", cam=((0.5, 0.5, 0.95), (0.5, 0.5, 0.87)), fx=["merge"]),
        dict(voice="Pack it into thick glacier ice, and the red light gets absorbed, so it glows blue.", hl={"BLUE"},
             bg="ice"),
    ])

VIDEOS = [
    dict(slug="snow", style="premium", spec=SNOW,
         title="Snow Isn't Actually White ❄️ #shorts",
         description="Every snowflake is clear ice, so why does snow look white? 🤯 Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #science #snow",
         sources=[]),
]
