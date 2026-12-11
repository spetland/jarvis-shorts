"""Day file 2026-12-11: lightning is about five times hotter than the Sun's surface.
Only 1 video today (a wood frog post from 12-10 already fills the 8:15 slot).
Premium style, real public-domain photos (see photos/2026-12-11/credits.json)."""
import os
DAY = "2026-12-11"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

LIGHTNING = dict(
    photos={"bolt": P("bolt"), "storm": P("storm"), "multi": P("multi")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Lightning is hotter than the Sun.", hl={"HOTTER", "SUN"},
             bg="bolt", cam=((0.6, 0.5, 1.0), (0.66, 0.45, 0.8)), fx=["glints"]),
        dict(voice="A single bolt heats the air around it to about 50,000 degrees Fahrenheit.", hl={"50,000"},
             bg="storm", cam=((0.4, 0.5, 0.95), (0.33, 0.55, 0.5)), fx=["glints"]),
        dict(voice="The Sun's surface is only about 10,000 degrees, so lightning is five times hotter.", hl={"FIVE", "TIMES"},
             bg="bolt", cam=((0.72, 0.6, 0.5), (0.62, 0.3, 0.55)), fx=["glints"]),
        dict(voice="That super-heated air blasts outward in a tiny fraction of a second.", hl={"BLASTS"},
             bg="storm", cam=((0.3, 0.7, 0.5), (0.4, 0.3, 0.9))),
        dict(voice="The blast makes a shock wave, and that's the thunder you hear!", hl={"THUNDER"},
             bg="bolt", cam=((0.5, 0.5, 0.9), (0.75, 0.75, 0.5))),
        dict(voice="And one flash can hold dozens of strokes, which is why lightning flickers.", hl={"DOZENS", "FLICKERS"},
             bg="multi", cam=((0.25, 0.38, 0.5), (0.72, 0.38, 0.5)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="lightning", style="premium", spec=LIGHTNING,
         title="Lightning Is Hotter Than the Sun ⚡ #shorts",
         description="One lightning bolt heats the air to about 50,000°F, five times hotter than the Sun's surface! ⚡ Do you count the seconds between lightning and thunder? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #weather #lightning",
         sources=["https://www.weather.gov/safety/lightning-temperature",
                  "https://www.nationalgeographic.com/environment/article/lightning",
                  "https://www.nesdis.noaa.gov/about/k-12-education/severe-weather/what-causes-lightning-and-thunder",
                  "https://www.weather.gov/mlb/what_is_lightning"]),
]
