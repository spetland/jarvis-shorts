"""Day file 2026-12-13-pm (noon batch): pronghorn speed, 8-minute sunlight, Crater Lake, Douglas-fir, Great Pyramid record.
Premium style, real public-domain/CC0 photos (see photos/2026-12-13-pm/credits.json)."""
import os
DAY = "2026-12-13-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

PRONGHORN = dict(
    photos={"run": P("pr2"), "pair": P("pr4"), "herd": P("pr3")},
    music=0, particles="dust",
    scenes=[
        dict(voice="America's fastest animal isn't a cat.", hl={"FASTEST"},
             bg="run", cam=((0.5, 0.5, 1.0), (0.56, 0.48, 0.8))),
        dict(voice="It's the pronghorn, and it can sprint around fifty five miles per hour.", hl={"PRONGHORN", "FIFTY", "FIVE"},
             bg="run", cam=((0.5, 0.5, 0.75), (0.6, 0.42, 0.6))),
        dict(voice="That makes it the second fastest land mammal on Earth, right behind the cheetah.", hl={"SECOND", "CHEETAH"},
             bg="pair", cam=((0.5, 0.5, 1.0), (0.62, 0.5, 0.55))),
        dict(voice="And over long distances, a pronghorn would leave a cheetah far behind.", hl={"LONG", "DISTANCES"},
             bg="herd", cam=((0.25, 0.5, 0.7), (0.75, 0.45, 0.7))),
        dict(voice="Scientists think it got so fast running from the American cheetah, which went extinct long ago.", hl={"AMERICAN", "CHEETAH"},
             bg="pair", cam=((0.45, 0.55, 0.5), (0.5, 0.5, 0.95))),
    ])

SUNLIGHT = dict(
    photos={"sun": P("sun"), "earth": P("earth")},
    music=2, particles="stars",
    scenes=[
        dict(voice="Sunlight is eight minutes old.", hl={"EIGHT"},
             bg="sun", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.8)), fx=["glints"]),
        dict(voice="The Sun is about ninety three million miles away from Earth.", hl={"MILLION"},
             bg="earth", cam=((0.5, 0.5, 1.0), (0.45, 0.5, 0.75))),
        dict(voice="Even at the speed of light, sunlight takes about eight minutes to reach us.", hl={"EIGHT", "MINUTES"},
             bg="sun", cam=((0.2, 0.3, 0.55), (0.7, 0.6, 0.55)), fx=["glints"]),
        dict(voice="So the sunshine warming your face left the Sun about eight minutes ago.", hl={"LEFT"},
             bg="earth", cam=((0.4, 0.55, 0.6), (0.5, 0.5, 0.95))),
        dict(voice="Before that, its energy spent tens of thousands of years zigzagging out of the Sun!", hl={"THOUSANDS"},
             bg="sun", cam=((0.5, 0.5, 0.45), (0.5, 0.5, 1.0)), fx=["glints"]),
    ])

CRATER = dict(
    photos={"aerial": P("cl1"), "lake": P("cl3"), "lake2": P("cl4")},
    music=1, particles="snow",
    scenes=[
        dict(voice="This lake fills a collapsed volcano.", hl={"VOLCANO"},
             bg="aerial", cam=((0.45, 0.45, 1.0), (0.48, 0.45, 0.6)), fx=["glints"]),
        dict(voice="Crater Lake in Oregon is the deepest lake in the United States.", hl={"DEEPEST"},
             bg="lake", cam=((0.4, 0.5, 1.0), (0.55, 0.5, 0.7)), fx=["glints"]),
        dict(voice="At its deepest point, it plunges about one thousand nine hundred forty three feet.", hl={"THOUSAND"},
             bg="lake2", cam=((0.3, 0.5, 0.6), (0.6, 0.55, 0.6)), fx=["glints"]),
        dict(voice="About seven thousand seven hundred years ago, a volcano called Mount Mazama erupted and caved in.", hl={"MAZAMA"},
             bg="aerial", cam=((0.6, 0.3, 0.5), (0.45, 0.4, 0.9))),
        dict(voice="No rivers flow into it, so it's filled almost entirely by rain and snow!", hl={"RAIN", "SNOW"},
             bg="lake", cam=((0.6, 0.45, 0.6), (0.4, 0.5, 0.95)), fx=["glints"]),
    ])

FIR = dict(
    photos={"cones": P("df1"), "needles": P("df2")},
    music=3, particles="snow",
    scenes=[
        dict(voice="This Christmas tree isn't a fir.", hl={"ISN'T"},
             bg="needles", cam=((0.5, 0.5, 1.0), (0.5, 0.4, 0.75))),
        dict(voice="Douglas-firs are a popular Christmas tree, but they aren't true firs at all.", hl={"TRUE"},
             bg="cones", cam=((0.5, 0.5, 1.0), (0.38, 0.55, 0.6))),
        dict(voice="True firs belong to a group called Abies, and the Douglas-fir isn't in it.", hl={"ABIES"},
             bg="needles", cam=((0.5, 0.25, 0.6), (0.5, 0.6, 0.6))),
        dict(voice="Its scientific name, Pseudotsuga, means false hemlock, and it isn't a hemlock either!", hl={"FALSE", "HEMLOCK"},
             bg="cones", cam=((0.6, 0.35, 0.6), (0.4, 0.6, 0.85))),
        dict(voice="Its cones have three pointed tips that look like tiny mice diving inside.", hl={"MICE"},
             bg="cones", cam=((0.35, 0.5, 0.9), (0.4, 0.55, 0.45))),
    ])

PYRAMID = dict(
    photos={"pyr": P("pyr3"), "blocks": P("pyr5"), "aerial": P("pyr4")},
    music=0, particles="dust",
    scenes=[
        dict(voice="The tallest for thirty eight centuries.", hl={"TALLEST", "CENTURIES"},
             bg="blocks", cam=((0.5, 0.5, 1.0), (0.5, 0.4, 0.75))),
        dict(voice="The Great Pyramid of Giza was built for the Egyptian pharaoh Khufu.", hl={"KHUFU"},
             bg="aerial", cam=((0.6, 0.3, 0.5), (0.5, 0.35, 0.8))),
        dict(voice="It's made of an estimated two point three million stone blocks.", hl={"MILLION"},
             bg="blocks", cam=((0.2, 0.6, 0.6), (0.75, 0.55, 0.6))),
        dict(voice="At about four hundred eighty one feet, it was the tallest human-made structure on Earth.", hl={"TALLEST"},
             bg="pyr", cam=((0.55, 0.15, 0.45), (0.55, 0.4, 0.9))),
        dict(voice="Nothing beat it until an English cathedral spire rose in the thirteen hundreds.", hl={"CATHEDRAL"},
             bg="pyr", cam=((0.4, 0.4, 0.75), (0.65, 0.4, 0.75))),
        dict(voice="Today it's shorter, because its smooth outer casing stones were removed long ago.", hl={"SHORTER"},
             bg="blocks", cam=((0.5, 0.5, 1.0), (0.45, 0.65, 0.55))),
    ])

VIDEOS = [
    dict(slug="pronghorn", style="premium", spec=PRONGHORN,
         title="America's Fastest Animal Isn't a Cat 💨 #shorts",
         description="Pronghorn can sprint around 55 mph, second only to the cheetah, and they can outlast one over long distances! 💨 Did you know this animal? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #pronghorn",
         sources=["https://www.nps.gov/yell/learn/nature/pronghorn.htm",
                  "https://www.nps.gov/thro/learn/nature/pronghorn.htm",
                  "https://www.nwf.org/Magazines/National-Wildlife/2010/Americas-Fastest-Land-Animal",
                  "https://www.discoverwildlife.com/mammals/fastest-land-mammal-in-americas"]),
    dict(slug="sunlight", style="premium", spec=SUNLIGHT,
         title="The Sunlight You Feel Is 8 Minutes Old ☀️ #shorts",
         description="Sunlight takes about 8 minutes to cross 93 million miles to Earth, after spending tens of thousands of years escaping the Sun! ☀️ Did that surprise you? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #sun",
         sources=["https://svs.gsfc.nasa.gov/11084",
                  "https://svs.gsfc.nasa.gov/11537",
                  "https://starchild.gsfc.nasa.gov/docs/StarChild/solar_system_level1/sun_know.html"]),
    dict(slug="craterlake", style="premium", spec=CRATER,
         title="This Lake Sits Inside a Collapsed Volcano 🌋 #shorts",
         description="Crater Lake, the deepest lake in the US, fills the caldera of Mount Mazama, which collapsed about 7,700 years ago! 🌋 Would you visit? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #craterlake",
         sources=["https://www.nps.gov/crla/learn/nature/crater-lake.htm",
                  "https://www.nps.gov/im/klmn/crla.htm",
                  "https://www.nps.gov/crla/learn/nature/mountmazamageology.htm",
                  "https://www.usgs.gov/volcanoes/crater-lake/science/eruption-history-mount-mazama-and-crater-lake-caldera"]),
    dict(slug="douglasfir", style="premium", spec=FIR,
         title="This Christmas Tree Isn't Actually a Fir 🎄 #shorts",
         description="Douglas-firs aren't true firs, and their name Pseudotsuga means 'false hemlock'! 🎄 What kind of tree do you put up? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #plants #christmastree",
         sources=["https://extension.oregonstate.edu/catalog/pub/ec-1502-understanding-names-oregon-trees",
                  "https://www.nps.gov/articles/000/douglas-fir.htm",
                  "https://libraryexhibits.uvm.edu/omeka/exhibits/show/uvmtrees/douglas-fir-tree"]),
    dict(slug="pyramid", style="premium", spec=PYRAMID,
         title="This Pyramid Was the Tallest for 3,800 Years 🔺 #shorts",
         description="The Great Pyramid of Giza was the tallest human-made structure for over 3,800 years! 🔺 What do you think is the most amazing ancient building? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #history #pyramids",
         sources=["https://www.history.com/articles/tallest-buildings-in-the-world",
                  "https://content.time.com/time/specials/packages/article/0,28804,2086522_2086523_2086588,00.html",
                  "https://www.nationalgeographic.com/history/article/giza-pyramids"]),
]
