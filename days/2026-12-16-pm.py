"""Day file 2026-12-16-pm (af_heart half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-16-pm/credits.json)."""
import os
DAY = "2026-12-16-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

SUN = dict(
    photos={"sun": P("sunv1"), "spots": P("sunv2"), "yellow": P("sunv0")},
    music=0, particles="stars",
    scenes=[
        dict(voice="The Sun is actually white.", hl={"WHITE"},
             bg="sun", cam=((0.5, 0.5, 0.95), (0.5, 0.5, 0.8)), fx=["glints"]),
        dict(voice="Its light mixes every color of the rainbow, and together they look white.", hl={"EVERY", "COLOR"},
             bg="spots", cam=((0.5, 0.5, 0.8), (0.5, 0.52, 0.55)), fx=["rays"]),
        dict(voice="From space, above our air, it would look bright white.", hl={"SPACE"},
             bg="space"),
        dict(voice="Down here, our atmosphere scatters blue light, so it looks yellow.", hl={"YELLOW"},
             bg="yellow", cam=((0.5, 0.5, 0.7), (0.5, 0.5, 0.95))),
        dict(voice="At sunset, even more blue scatters away, so it glows orange and red!", hl={"ORANGE", "RED"},
             bg="sunset"),
    ])

TURKEY = dict(
    photos={"tom": P("tk3"), "fly": P("tk1"), "roost": P("tk4"), "fly2": P("tk2")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Wild turkeys can actually fly.", hl={"FLY"},
             bg="tom", cam=((0.66, 0.58, 0.7), (0.7, 0.55, 0.55))),
        dict(voice="They burst off the ground in short, powerful flights.", hl={"POWERFUL"},
             bg="fly", cam=((0.45, 0.6, 0.75), (0.42, 0.55, 0.55))),
        dict(voice="Every night, they fly up into the trees to sleep safely.", hl={"TREES"},
             bg="roost", cam=((0.3, 0.5, 1.0), (0.7, 0.5, 1.0))),
        dict(voice="It's farm turkeys that are bred too heavy to get off the ground.", hl={"HEAVY"},
             bg="tom", cam=((0.62, 0.6, 0.45), (0.55, 0.55, 0.7))),
        dict(voice="So the turkey on your table could never fly, but its wild cousins can!", hl={"WILD"},
             bg="fly2", cam=((0.5, 0.55, 1.0), (0.55, 0.55, 0.8))),
    ])

SNOWFLAKE = dict(
    photos={"flake": P("flake1"), "plates": P("flake2")},
    music=2, particles="snow",
    scenes=[
        dict(voice="Every snowflake has six sides.", hl={"SIX"},
             bg="flake", cam=((0.5, 0.45, 0.8), (0.5, 0.45, 0.6)), fx=["glints"]),
        dict(voice="When water freezes, its molecules lock together in a six-sided pattern.", hl={"SIX-SIDED"},
             bg="plates", cam=((0.42, 0.4, 0.6), (0.48, 0.42, 0.45)), fx=["glints"]),
        dict(voice="So every arm grows from that same shape.", hl={"ARM"},
             bg="flake", cam=((0.5, 0.3, 0.5), (0.5, 0.55, 0.5)), fx=["glints"]),
        dict(voice="A Vermont farmer took the first snowflake photo back in 1885.", hl={"FIRST"},
             bg="flake", cam=((0.5, 0.4, 0.45), (0.45, 0.5, 0.7)), fx=["glints"]),
        dict(voice="He went on to photograph more than five thousand of them!", hl={"FIVE", "THOUSAND"},
             bg="ice", fx=["glints"]),
    ])

CAVE = dict(
    photos={"hall": P("cave1"), "path": P("cave2")},
    music=3, particles="dust",
    scenes=[
        dict(voice="This cave is over four hundred miles long.", hl={"FOUR", "HUNDRED"},
             hook_text="This Cave Is Over 400 Miles Long",
             bg="hall", cam=((0.3, 0.5, 0.7), (0.35, 0.5, 0.55))),
        dict(voice="Mammoth Cave, in Kentucky, is the longest known cave system on Earth.", hl={"LONGEST"},
             bg="path", cam=((0.5, 0.5, 0.9), (0.55, 0.55, 0.6))),
        dict(voice="Explorers have mapped about 426 miles of tunnels so far.", hl={"426"},
             bg="hall", cam=((0.2, 0.55, 0.6), (0.6, 0.5, 0.6))),
        dict(voice="And explorers keep discovering new passages, so the cave keeps getting longer!", hl={"LONGER"},
             bg="path", cam=((0.6, 0.6, 0.5), (0.45, 0.45, 0.8))),
    ])

TERN = dict(
    photos={"close": P("tern3"), "sky": P("tern2"), "marsh": P("tern4"), "art": P("tern1")},
    music=0, particles="dust",
    scenes=[
        dict(voice="This bird flies 44,000 miles a year.", hl={"44,000"},
             hook_text="This Bird Flies 44,000 Miles a Year",
             bg="close", cam=((0.5, 0.4, 1.0), (0.52, 0.4, 0.85))),
        dict(voice="Arctic terns migrate from the Arctic to Antarctica and back every year.", hl={"ANTARCTICA"},
             bg="sky", cam=((0.47, 0.5, 0.7), (0.47, 0.5, 0.45))),
        dict(voice="That's like flying around the whole Earth almost twice.", hl={"TWICE"},
             bg="marsh", cam=((0.3, 0.5, 1.0), (0.6, 0.55, 0.7))),
        dict(voice="Because they chase summer, they get two summers every year.", hl={"TWO", "SUMMERS"},
             bg="art", cam=((0.5, 0.35, 0.8), (0.5, 0.4, 0.6))),
        dict(voice="And no animal on Earth migrates farther!", hl={"FARTHER"},
             bg="close", cam=((0.55, 0.45, 0.5), (0.45, 0.5, 0.85))),
    ])

APPLE = dict(
    photos={"red": P("ap1"), "desk": P("ap3")},
    music=1, particles="bubbles",
    scenes=[
        dict(voice="Apples are about one quarter air.", hl={"AIR"},
             bg="desk", cam=((0.44, 0.58, 0.85), (0.45, 0.6, 0.7))),
        dict(voice="Tiny air pockets fill the spaces between the cells inside the fruit.", hl={"POCKETS"},
             bg="red", cam=((0.5, 0.5, 0.8), (0.5, 0.48, 0.5))),
        dict(voice="That makes an apple less dense than water, so it floats.", hl={"FLOATS"},
             bg="ocean"),
        dict(voice="Drop a fresh apple into a bowl of water, and it bobs right back up.", hl={"BOBS"},
             bg="red", cam=((0.5, 0.45, 0.55), (0.5, 0.55, 0.8))),
        dict(voice="That's why bobbing for apples actually works!", hl={"BOBBING"},
             bg="desk", cam=((0.48, 0.55, 0.5), (0.5, 0.55, 0.85))),
    ])

MOON = dict(
    photos={"moon": P("moonv"), "seis": P("moon1"), "walk": P("moon3")},
    music=2, particles="stars",
    scenes=[
        dict(voice="The Moon has earthquakes too.", hl={"EARTHQUAKES"},
             hook_text="The Moon Has Earthquakes Too",
             bg="moon", cam=((0.5, 0.5, 0.95), (0.5, 0.5, 0.8))),
        dict(voice="Apollo astronauts left seismometers there that recorded moonquakes for years.", hl={"MOONQUAKES"},
             bg="seis", cam=((0.5, 0.55, 0.8), (0.5, 0.6, 0.55))),
        dict(voice="Some shallow moonquakes kept shaking for over ten minutes.", hl={"TEN", "MINUTES"},
             bg="walk", cam=((0.5, 0.5, 1.0), (0.55, 0.45, 0.6))),
        dict(voice="NASA thinks it's because the Moon is slowly shrinking as it cools.", hl={"SHRINKING"},
             bg="moon", cam=((0.45, 0.45, 0.55), (0.55, 0.55, 0.55))),
        dict(voice="Its crust wrinkles, like a grape shrinking into a raisin!", hl={"RAISIN"},
             bg="space"),
    ])

SEQUOIA = dict(
    photos={"up": P("sq3"), "grove": P("sq2"), "fog": P("sq4")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Earth's biggest tree is about two thousand years old.", hl={"BIGGEST"},
             hook_text="Earth's Biggest Tree Is 2,000 Years Old",
             bg="up", cam=((0.5, 0.5, 0.75), (0.5, 0.4, 0.6))),
        dict(voice="This giant sequoia in California has a name: General Sherman.", hl={"SEQUOIA"},
             bg="grove", cam=((0.55, 0.5, 0.9), (0.55, 0.45, 0.6))),
        dict(voice="It stands about 275 feet tall.", hl={"275"},
             bg="fog", cam=((0.45, 0.42, 0.6), (0.45, 0.3, 0.6))),
        dict(voice="Its trunk is about 36 feet wide at the bottom.", hl={"36", "FEET"},
             bg="up", cam=((0.3, 0.6, 0.6), (0.7, 0.6, 0.6))),
        dict(voice="No other living tree on Earth has more wood in its trunk!", hl={"WOOD"},
             bg="grove", cam=((0.4, 0.5, 0.6), (0.6, 0.5, 0.9))),
    ])

VIDEOS = [
    dict(slug="sun", style="premium", spec=SUN,
         title="The Sun Is Actually White ☀️ #shorts",
         description="Sunlight mixes every color, so the Sun is really white. Our atmosphere just makes it look yellow! ☀️ Did you think it was yellow? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #sun",
         sources=["https://eclipse2017.nasa.gov/what-color-sun",
                  "https://solar-center.stanford.edu/SID/activities/GreenSun"]),
    dict(slug="turkey", style="premium", spec=TURKEY,
         title="Wild Turkeys Can Actually Fly 🦃 #shorts",
         description="Wild turkeys fly in short, powerful bursts and sleep up in trees every night. Only heavy farm turkeys can't! 🦃 Have you ever seen one fly? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #turkey",
         sources=["https://www.audubon.org/field-guide/bird/wild-turkey",
                  "https://www.livescience.com/32229-can-turkeys-fly.html",
                  "https://www.nwtf.org/content-hub/appreciating-the-roost"]),
    dict(slug="snowflake", style="premium", spec=SNOWFLAKE,
         title="Every Snowflake Has Six Sides ❄️ #shorts",
         description="Water molecules freeze into a six-sided pattern, so every snowflake has six arms! The first snowflake photo was taken in Vermont in 1885. ❄️ Has it snowed where you live? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #weather #snowflake",
         sources=["https://www.smithsonianmag.com/smart-news/snowflakes-may-have-different-designs-but-they-always-have-six-sides-172052136/",
                  "https://www.metoffice.gov.uk/learning/snow/snowflake",
                  "https://www.guinnessworldrecords.com/world-records/606626-first-photograph-of-a-snowflake",
                  "https://siarchives.si.edu/node/34179"]),
    dict(slug="mammothcave", style="premium", spec=CAVE,
         title="This Cave Is Over 400 Miles Long 🕳️ #shorts",
         description="Kentucky's Mammoth Cave is the longest known cave on Earth, with about 426 miles mapped so far! 🕳️ Would you explore it? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #mammothcave",
         sources=["https://www.nps.gov/maca/learn/news/mammoth-cave-just-got-a-little-more-mammoth.htm",
                  "https://www.nps.gov/articles/000/exploring-the-worlds-longest-known-cave.htm"]),
    dict(slug="arctictern", style="premium", spec=TERN,
         title="This Bird Flies 44,000 Miles a Year 🐦 #shorts",
         description="Arctic terns fly from the Arctic to Antarctica and back each year, about 44,000 miles, the longest migration of any animal! 🐦 Where would you fly? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #arctictern",
         sources=["https://phys.org/news/2010-01-arctic-terns-longest-animal-migration.html",
                  "https://www.livescience.com/6022-record-migration-small-birds-travel-50-000-miles.html",
                  "https://oceana.org/marine-life/arctic-tern/"]),
    dict(slug="apple", style="premium", spec=APPLE,
         title="Apples Are About One Quarter Air 🍎 #shorts",
         description="About 25% of an apple's volume is air, which is why apples float! 🍎 Have you ever bobbed for apples? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #apples",
         sources=["https://webarchive.library.unt.edu/eot2008/20090109075824/http://content.fsa.usda.gov/fsakids/Zip_Color_Sheets/2apples.pdf",
                  "https://www.freshplaza.com/north-america/article/2162560/why-do-apples-float"]),
    dict(slug="moonquakes", style="premium", spec=MOON,
         title="The Moon Has Earthquakes Too 🌕 #shorts",
         description="Apollo seismometers recorded moonquakes, some lasting over 10 minutes. NASA links them to the Moon slowly shrinking! 🌕 Would you visit the Moon? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #moon",
         sources=["https://science.nasa.gov/moon/moonquakes",
                  "https://www.nasa.gov/press-release/goddard/2019/moonquakes",
                  "https://cmns.umd.edu/news-events/news/moon-quaking-it-shrinks"]),
    dict(slug="sequoia", style="premium", spec=SEQUOIA,
         title="Earth's Biggest Tree Is 2,000 Years Old 🌲 #shorts",
         description="General Sherman, a giant sequoia in California, is about 275 feet tall and the largest living tree by trunk volume! 🌲 Would you visit it? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #nature #sequoia",
         sources=["https://www.nps.gov/seki/learn/nature/sherman.htm",
                  "https://www.guinnessworldrecords.com/world-records/largest-living-tree"]),
]
