"""Day file 2026-12-10: wood frogs freeze solid, Earth is nearest the Sun in January, cranberries float.
Premium style, real public-domain/CC0 photos (see photos/2026-12-10/credits.json)."""
import os
DAY = "2026-12-10"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

FROG = dict(
    photos={"frog1": P("frog1"), "frog2": P("frog2"), "frog3": P("frog3")},
    music=0, particles="snow",
    scenes=[
        dict(voice="This frog freezes solid every winter.", hl={"FREEZES", "SOLID"},
             bg="frog1", cam=((0.45, 0.5, 1.0), (0.44, 0.5, 0.85))),
        dict(voice="The wood frog hides under dead leaves while ice spreads through its body.", hl={"ICE"},
             bg="frog2", cam=((0.55, 0.5, 0.95), (0.42, 0.47, 0.55))),
        dict(voice="Its heart stops beating, and it stops breathing completely.", hl={"HEART", "STOPS"},
             bg="frog3", cam=((0.4, 0.45, 0.9), (0.3, 0.42, 0.45))),
        dict(voice="Sugar packed into its cells works like antifreeze, protecting them from damage.", hl={"SUGAR", "ANTIFREEZE"},
             bg="ice"),
        dict(voice="When spring arrives, it thaws out, and its heart starts beating again.", hl={"SPRING", "AGAIN"},
             bg="frog1", cam=((0.5, 0.5, 0.9), (0.3, 0.45, 0.5))),
        dict(voice="In Alaska, these frogs can stay frozen for up to seven months!", hl={"SEVEN"},
             bg="frog2", cam=((0.4, 0.45, 0.5), (0.6, 0.5, 0.95))),
    ])

EARTH = dict(
    photos={"earth": P("earth"), "sun": P("sun")},
    music=2, particles="stars",
    scenes=[
        dict(voice="We're nearest the Sun in January.", hl={"NEAREST", "JANUARY"},
             bg="earth", cam=((0.5, 0.5, 1.0), (0.5, 0.48, 0.85)), fx=["glints"]),
        dict(voice="In early January, Earth is about three million miles closer than in July.", hl={"THREE", "MILLION"},
             bg="sun", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.6))),
        dict(voice="Yet that's exactly when the northern half of the planet shivers through winter.", hl={"WINTER"},
             bg="earth", cam=((0.5, 0.45, 0.8), (0.42, 0.32, 0.45))),
        dict(voice="That's because seasons come from Earth's tilt, not its distance from the Sun.", hl={"TILT"},
             bg="earth", cam=((0.42, 0.32, 0.5), (0.5, 0.5, 0.95))),
        dict(voice="In winter, your half leans away, so sunlight arrives low and weak.", hl={"AWAY"},
             bg="space"),
        dict(voice="Meanwhile, in the Southern Hemisphere, January is the middle of summer!", hl={"SUMMER"},
             bg="earth", cam=((0.45, 0.4, 0.6), (0.52, 0.7, 0.5)), fx=["glints"]),
    ])

CRANBERRY = dict(
    photos={"c1": P("c1"), "c2": P("c2"), "c4": P("c4"), "c5": P("c5"), "c6": P("c6")},
    music=1, particles="bubbles",
    scenes=[
        dict(voice="Cranberries float like tiny balloons.", hl={"FLOAT"},
             bg="c2", cam=((0.5, 0.45, 1.0), (0.5, 0.42, 0.8)), fx=["glints"]),
        dict(voice="Each berry has four little air pockets hidden inside.", hl={"FOUR", "AIR"},
             bg="c5", cam=((0.5, 0.5, 0.95), (0.4, 0.55, 0.45))),
        dict(voice="They actually grow on low vines in dry, sandy beds, not underwater.", hl={"VINES"},
             bg="c5", cam=((0.35, 0.55, 0.6), (0.65, 0.5, 0.7))),
        dict(voice="At harvest, farmers flood the bogs and shake the berries loose.", hl={"FLOOD"},
             bg="c1", cam=((0.4, 0.5, 1.0), (0.55, 0.6, 0.6)), fx=["glints"]),
        dict(voice="Millions of berries bob to the surface, turning the water bright red.", hl={"MILLIONS", "RED"},
             bg="c4", cam=((0.25, 0.5, 0.8), (0.75, 0.5, 0.8))),
        dict(voice="And Wisconsin grows more cranberries than any other state!", hl={"WISCONSIN"},
             bg="c6", cam=((0.5, 0.5, 1.0), (0.45, 0.55, 0.6)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="wood_frog", style="premium", spec=FROG,
         title="This Frog Freezes Solid Every Winter 🐸 #shorts",
         description="No heartbeat, no breathing, frozen for months, then it hops away in spring! 🧊 Would you rather freeze or hibernate? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #frogs",
         sources=["https://www.nps.gov/gaar/learn/nature/wood-frog-page-2.htm",
                  "https://uaf.edu/news/archives/news-archives-2010-2021/alaska-frogs.php",
                  "https://www.open.edu/openlearn/nature-environment/natural-history/surviving-the-winter/content-section-1.4.3"]),
    dict(slug="perihelion", style="premium", spec=EARTH,
         title="We're Closest to the Sun in January ☀️ #shorts",
         description="Earth is about 3 million miles nearer the Sun in January, so why is it cold? 🌍 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #earth",
         sources=["https://spaceplace.nasa.gov/seasons/en/",
                  "https://aa.usno.navy.mil/faq/seasons_orbit"]),
    dict(slug="cranberries", style="premium", spec=CRANBERRY,
         title="Cranberries Have Secret Air Pockets 🎈 #shorts",
         description="Four tiny air pockets let cranberries float, so farmers flood the bogs to harvest them! 🌊 Have you ever seen a cranberry bog? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #cranberries",
         sources=["https://health.extension.wisc.edu/hotm/cranberries-activity-guide",
                  "https://cropsandsoils.extension.wisc.edu/articles/field-notes-episode-1-cranberry-production",
                  "https://seagrant.wisc.edu/blog/will-you-be-eating-wisconsins-state-fruit-this-week"]),
]
