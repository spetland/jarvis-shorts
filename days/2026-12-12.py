"""Day file 2026-12-12: a day on Venus outlasts its year; honeybees shiver to heat their winter cluster.
Premium style, real public-domain photos (see photos/2026-12-12/credits.json)."""
import os
DAY = "2026-12-12"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

VENUS = dict(
    photos={"venus": P("venus"), "maat": P("maat")},
    music=2, particles="stars",
    scenes=[
        dict(voice="On Venus, a day outlasts a year.", hl={"DAY", "YEAR"},
             bg="venus", cam=((0.5, 0.5, 1.0), (0.48, 0.48, 0.85)), fx=["glints"]),
        dict(voice="Venus takes about 243 Earth days to spin around just once.", hl={"243"},
             bg="venus", cam=((0.35, 0.45, 0.6), (0.6, 0.55, 0.55))),
        dict(voice="But it zooms all the way around the Sun in only 225 days.", hl={"225"},
             bg="venus", cam=((0.5, 0.5, 0.95), (0.5, 0.5, 0.7))),
        dict(voice="So one spin takes longer than one whole trip around the Sun!", hl={"LONGER"},
             bg="maat", cam=((0.45, 0.4, 0.95), (0.47, 0.3, 0.55))),
        dict(voice="Venus also spins backward, so the Sun rises in the west.", hl={"BACKWARD", "WEST"},
             bg="maat", cam=((0.25, 0.6, 0.6), (0.7, 0.55, 0.6))),
        dict(voice="And from one sunrise to the next takes about 117 Earth days.", hl={"117"},
             bg="venus", cam=((0.6, 0.6, 0.5), (0.5, 0.5, 0.95)), fx=["glints"]),
    ])

BEES = dict(
    photos={"bee": P("bee"), "comb": P("comb"), "comb2": P("comb2")},
    music=3, particles="snow",
    scenes=[
        dict(voice="Honeybees shiver to survive winter.", hl={"SHIVER"},
             bg="bee", cam=((0.5, 0.5, 1.0), (0.52, 0.6, 0.8))),
        dict(voice="When it gets cold, thousands of bees squeeze together into a tight ball called a cluster.", hl={"CLUSTER"},
             bg="bee", cam=((0.3, 0.3, 0.6), (0.6, 0.65, 0.6))),
        dict(voice="Bees in the middle shiver their flight muscles, but keep their wings perfectly still.", hl={"SHIVER", "STILL"},
             bg="comb2", cam=((0.42, 0.5, 0.95), (0.37, 0.52, 0.62)), fx=["glints"]),
        dict(voice="That shivering keeps the center above 90 degrees, even when it's freezing outside!", hl={"90"},
             bg="bee", cam=((0.55, 0.6, 0.45), (0.55, 0.6, 0.75))),
        dict(voice="Bees take turns, moving from the chilly outside to the warm middle.", hl={"TURNS"},
             bg="comb", cam=((0.4, 0.55, 0.65), (0.33, 0.55, 0.45))),
        dict(voice="And their heater fuel is the honey they stored up all summer.", hl={"HONEY"},
             bg="comb2", cam=((0.36, 0.5, 0.55), (0.45, 0.5, 0.95))),
    ])

VIDEOS = [
    dict(slug="venus", style="premium", spec=VENUS,
         title="A Day on Venus Is Longer Than Its Year 🪐 #shorts",
         description="Venus spins once every 243 Earth days but circles the Sun in just 225! 🪐 Would you want a sunrise every 117 days? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #venus",
         sources=["https://starchild.gsfc.nasa.gov/docs/StarChild/solar_system_level2/venus.html",
                  "https://spaceplace.nasa.gov/all-about-venus/en/",
                  "https://blogs.esa.int/venustransit/venus-and-earth-worlds-apart-transit-of-venus-blog.html"]),
    dict(slug="bees", style="premium", spec=BEES,
         title="Honeybees Shiver to Survive Winter 🐝 #shorts",
         description="In winter, honeybees huddle into a ball and shiver their flight muscles to keep the center above 90°F! 🐝 Did you know bees stay awake all winter? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #bees",
         sources=["https://entomology.umd.edu/news-events/news/where-do-campus-bees-go-winter",
                  "https://fieldreport.caes.uga.edu/news/where-do-bees-go-in-the-winter/",
                  "https://extension.psu.edu/honey-bee-management-throughout-the-seasons",
                  "https://www.uaex.uada.edu/farm-ranch/special-programs/beekeeping/uabeeblog/posts/coldcomfort.aspx"]),
]
