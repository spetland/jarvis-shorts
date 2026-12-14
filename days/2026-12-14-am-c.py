"""Make-up videos for the 2026-12-14 morning batch (4 missed slots). Voice: am_adam."""
import os
DAY = "2026-12-14-am-b"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

RINGS = dict(
    photos={"s1": P("sat1"), "s2": P("sat2")},
    music=3, particles="stars",
    scenes=[
        dict(voice="Saturn's rings might be younger than dinosaurs.", hl={"DINOSAURS"},
             bg="s1", cam=((0.5, 0.45, 0.75), (0.5, 0.45, 0.6)), fx=["glints"]),
        dict(voice="NASA's Cassini spacecraft dove between the planet and its rings twenty-two times.", hl={"CASSINI"},
             bg="s2", cam=((0.4, 0.3, 0.9), (0.55, 0.25, 0.6))),
        dict(voice="It found the rings are almost pure water ice, barely dusty at all.", hl={"ICE"},
             bg="s2", cam=((0.6, 0.25, 0.55), (0.75, 0.3, 0.45)), fx=["glints"]),
        dict(voice="That suggests they formed only ten to one hundred million years ago, while Saturn is four and a half billion.", hl={"MILLION"},
             bg="s1", cam=((0.45, 0.45, 0.55), (0.5, 0.45, 1.0)), fx=["glints"]),
    ])

FOOTPRINTS = dict(
    photos={"m2": P("mo2")},
    music=0, particles="stars",
    scenes=[
        dict(voice="Footprints on the Moon could last millions of years.", hl={"MILLIONS"},
             bg="m2", cam=((0.38, 0.27, 0.55), (0.38, 0.27, 0.4)), fx=["glints"]),
        dict(voice="The Moon has no wind and no rain to wipe them away.", hl={"WIND", "RAIN"},
             bg="space"),
        dict(voice="NASA's lunar orbiter has even photographed the trails Apollo astronauts left behind.", hl={"APOLLO"},
             bg="m2", cam=((0.38, 0.3, 0.45), (0.4, 0.35, 0.8))),
        dict(voice="Only tiny space rocks slowly churn the dust, so the prints fade over ages.", hl={"AGES"},
             bg="space"),
    ])

EAGLE = dict(
    photos={"e1": P("eg1"), "e2": P("eg2")},
    music=2, particles="dust",
    scenes=[
        dict(voice="Bald eagles almost disappeared from America.", hl={"DISAPPEARED"},
             bg="e1", cam=((0.55, 0.42, 0.7), (0.55, 0.4, 0.5))),
        dict(voice="By 1963, only about four hundred seventeen nesting pairs were left in the lower forty-eight.", hl={"SEVENTEEN"},
             bg="e2", cam=((0.42, 0.6, 0.7), (0.42, 0.58, 0.5))),
        dict(voice="The pesticide DDT made their eggshells too thin, until it was banned in 1972.", hl={"DDT"},
             bg="e1", cam=((0.62, 0.62, 0.6), (0.62, 0.55, 0.75))),
        dict(voice="Now there are more than three hundred thousand bald eagles across the country.", hl={"THOUSAND"},
             bg="e1", cam=((0.55, 0.45, 0.5), (0.6, 0.5, 1.0))),
    ])

OTTER = dict(
    photos={"o3": P("ot3"), "o4": P("ot4")},
    music=1, particles="bubbles",
    scenes=[
        dict(voice="Sea otters carry their own rocks.", hl={"ROCKS"},
             bg="o4", cam=((0.6, 0.35, 0.7), (0.6, 0.32, 0.55))),
        dict(voice="They float on their backs and smash shellfish against a stone on their belly.", hl={"STONE"},
             bg="o3", cam=((0.56, 0.45, 0.8), (0.56, 0.4, 0.55)), fx=["glints"]),
        dict(voice="A loose pouch of skin under each arm can hold a favorite rock for later.", hl={"POUCH"},
             bg="o4", cam=((0.5, 0.5, 0.6), (0.55, 0.4, 0.5))),
        dict(voice="Using tools saves their teeth from cracking hard shells.", hl={"TEETH"},
             bg="o3", cam=((0.56, 0.42, 0.5), (0.55, 0.5, 1.0)), fx=["glints"]),
    ])

VIDEOS_ALL = [
    dict(slug="saturn_rings", style="premium", spec=RINGS,
         title="Saturn's Rings May Be Younger Than Dinosaurs 🪐 #shorts",
         description="NASA's Cassini found Saturn's rings are nearly pure ice and may be only 10 to 100 million years old! 🦖 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #saturn",
         sources=["https://science.nasa.gov/missions/cassini/nasas-cassini-data-show-saturns-rings-relatively-new/",
                  "https://news.cornell.edu/stories/2019/01/saturns-icy-rings-reveal-another-secret-theyre-young"]),
    dict(slug="moon_footprints", style="premium", spec=FOOTPRINTS,
         title="Footprints on the Moon Could Last Millions of Years 👣 #shorts",
         description="With no wind or rain, Apollo footprints could stay on the Moon for millions of years! 🌕 Would you leave your footprint there? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #moon",
         sources=["https://www.space.com/35352-eugene-cernan-moon-legacy-footprints.html",
                  "https://bigthink.com/starts-with-a-bang/astronaut-footprints-disappearing-moon/"]),
    dict(slug="eagle_comeback", style="premium", spec=EAGLE,
         title="Bald Eagles Almost Disappeared 🦅 #shorts",
         description="Only 417 nesting pairs were left in 1963. Today there are over 300,000 bald eagles in the lower 48! 🇺🇸 Have you seen one in the wild? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #birds #baldeagle",
         sources=["https://www.fws.gov/carp/sites/default/files/documents/bald-eagle-fact-sheet.pdf",
                  "https://fws.gov/press-release/2021-03/americas-bald-eagle-population-continues-soar"]),
    dict(slug="otter_tools", style="premium", spec=OTTER,
         title="Sea Otters Carry Their Own Rocks 🦦 #shorts",
         description="Sea otters use rocks as tools to crack open shellfish, and keep favorites in a pouch under their arm! 🪨 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #seaotter",
         sources=["https://www.nationalgeographic.com/animals/article/sea-otters-archaeology-tool-use-california",
                  "https://www.npr.org/2024/05/20/1252214990/sea-otters-tool-use-favorite-foods-disappearing"]),
]

VIDEOS = [v for v in VIDEOS_ALL if v["slug"] in ("saturn_rings", "moon_footprints")]
