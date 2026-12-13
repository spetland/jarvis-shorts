"""Day file 2026-12-13-am (morning batch): snowshoe hare coat, aurora colors, Antarctica desert, peanuts, narwhal tusk.
Premium style, real public-domain/CC0 photos (see photos/2026-12-13-am/credits.json)."""
import os
DAY = "2026-12-13-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

HARE = dict(
    photos={"summer": P("hare_s"), "winter": P("hare_w"), "tracks": P("tracks")},
    music=0, particles="snow",
    scenes=[
        dict(voice="This hare changes color every winter.", hl={"COLOR"},
             bg="winter", cam=((0.52, 0.5, 1.0), (0.54, 0.48, 0.8)), fx=["glints"]),
        dict(voice="In summer, snowshoe hares are brown, perfect for hiding in the forest.", hl={"BROWN"},
             bg="summer", cam=((0.45, 0.5, 1.0), (0.5, 0.55, 0.6))),
        dict(voice="But every fall, they shed and grow a brand new coat of white fur.", hl={"WHITE"},
             bg="winter", cam=((0.4, 0.5, 0.9), (0.55, 0.45, 0.55)), fx=["glints"]),
        dict(voice="The switch is triggered by shorter days, not by snow or cold.", hl={"SHORTER", "DAYS"},
             bg="summer", cam=((0.5, 0.6, 0.55), (0.45, 0.45, 0.85))),
        dict(voice="The whole change takes about ten weeks.", hl={"TEN", "WEEKS"},
             bg="winter", cam=((0.56, 0.45, 0.5), (0.5, 0.5, 0.9))),
        dict(voice="And their huge, furry back feet work like snowshoes on deep snow!", hl={"SNOWSHOES"},
             bg="tracks", cam=((0.5, 0.3, 0.9), (0.5, 0.75, 0.9)), fx=["glints"]),
    ])

AURORA = dict(
    photos={"aurora": P("aur1"), "igloo": P("aur_igloo"), "iss": P("aur_iss")},
    music=2, particles="stars",
    scenes=[
        dict(voice="Aurora colors come from glowing air.", hl={"GLOWING"},
             bg="aurora", cam=((0.55, 0.5, 1.0), (0.6, 0.4, 0.8)), fx=["glints"]),
        dict(voice="Particles from the Sun slam into gases high above the Earth.", hl={"SUN"},
             bg="igloo", cam=((0.2, 0.4, 1.0), (0.8, 0.4, 1.0))),
        dict(voice="Oxygen glows green, the most common aurora color.", hl={"OXYGEN", "GREEN"},
             bg="aurora", cam=((0.62, 0.3, 0.7), (0.55, 0.35, 0.5)), fx=["glints"]),
        dict(voice="Even higher up, oxygen can also glow a deep red.", hl={"RED"},
             bg="igloo", cam=((0.7, 0.4, 0.6), (0.4, 0.35, 0.6))),
        dict(voice="And nitrogen adds blue and purple near the bottom edge.", hl={"NITROGEN", "PURPLE"},
             bg="aurora", cam=((0.3, 0.6, 0.6), (0.5, 0.6, 0.8))),
        dict(voice="Astronauts on the Space Station can even look down on auroras from above!", hl={"ABOVE"},
             bg="iss", cam=((0.3, 0.6, 1.0), (0.6, 0.65, 1.0)), fx=["glints"]),
    ])

ANTARCTICA = dict(
    photos={"sheet": P("ant1"), "glacier": P("glacier"), "dry": P("dry")},
    music=1, particles="snow",
    scenes=[
        dict(voice="The biggest desert is frozen solid.", hl={"DESERT", "FROZEN"},
             bg="sheet", cam=((0.5, 0.5, 1.0), (0.55, 0.6, 0.8)), fx=["glints"]),
        dict(voice="A desert isn't about heat, it's about how little rain or snow falls.", hl={"LITTLE"},
             bg="glacier", cam=((0.2, 0.5, 1.0), (0.75, 0.5, 1.0)), fx=["glints"]),
        dict(voice="The middle of Antarctica gets less than a fifth of an inch a year.", hl={"FIFTH"},
             bg="sheet", cam=((0.3, 0.55, 0.8), (0.7, 0.6, 0.6)), fx=["glints"]),
        dict(voice="That makes Antarctica the largest desert on Earth, even bigger than the Sahara.", hl={"LARGEST", "SAHARA"},
             bg="glacier", cam=((0.6, 0.55, 0.55), (0.45, 0.5, 0.95))),
        dict(voice="And its Dry Valleys are bare rock, with almost no ice or snow at all.", hl={"BARE", "ROCK"},
             bg="dry", cam=((0.5, 0.5, 1.0), (0.5, 0.45, 0.55))),
    ])

PEANUT = dict(
    photos={"plant": P("pnut_ill"), "nuts": P("pnut_plant")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Peanuts aren't actually nuts.", hl={"AREN'T"},
             bg="nuts", cam=((0.5, 0.5, 1.0), (0.5, 0.35, 0.7))),
        dict(voice="They're legumes, in the same plant family as peas and beans.", hl={"LEGUMES"},
             bg="plant", cam=((0.5, 0.35, 1.0), (0.45, 0.3, 0.7))),
        dict(voice="Peanut flowers bloom above ground, then grow long stalks called pegs.", hl={"PEGS"},
             bg="plant", cam=((0.3, 0.35, 0.55), (0.15, 0.62, 0.5))),
        dict(voice="The pegs push down into the soil, and the peanuts grow underground!", hl={"UNDERGROUND"},
             bg="plant", cam=((0.4, 0.7, 0.55), (0.4, 0.78, 0.75))),
        dict(voice="Fruit that ripens underground like this even has a name: geocarpy.", hl={"GEOCARPY"},
             bg="nuts", cam=((0.4, 0.65, 0.6), (0.6, 0.85, 0.8))),
    ])

NARWHAL = dict(
    photos={"pod": P("pod"), "two": P("two")},
    music=1, particles="bubbles",
    scenes=[
        dict(voice="A narwhal's tusk is actually a tooth.", hl={"TOOTH"},
             bg="pod", cam=((0.25, 0.5, 1.0), (0.4, 0.5, 1.0)), fx=["glints"]),
        dict(voice="It's a long spiral canine tooth that grows right through the upper lip.", hl={"SPIRAL", "LIP"},
             bg="two", cam=((0.12, 0.58, 0.4), (0.42, 0.58, 0.4))),
        dict(voice="On males, it can grow up to about nine feet long.", hl={"NINE", "FEET"},
             bg="pod", cam=((0.1, 0.45, 0.9), (0.55, 0.55, 0.9)), fx=["glints"]),
        dict(voice="Some narwhals even grow two tusks!", hl={"TWO"},
             bg="two", cam=((0.45, 0.58, 0.4), (0.15, 0.58, 0.42))),
        dict(voice="Scientists think the tusk may even sense changes in the seawater around it.", hl={"SENSE"},
             bg="pod", cam=((0.65, 0.5, 0.8), (0.4, 0.5, 1.0)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="hare", style="premium", spec=HARE,
         title="This Hare Changes Color Every Winter 🐇 #shorts",
         description="Snowshoe hares swap a brown summer coat for a white winter one, triggered by shorter days! 🐇 Which camouflage do you like better? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #snowshoehare",
         sources=["https://www.nps.gov/romo/learn/nature/snowshoe_hare.htm",
                  "https://www.usgs.gov/programs/climate-adaptation-science-centers/science/can-camouflage-keep-climate-change-connecting",
                  "https://www.nps.gov/articles/snowshoe-hare.htm",
                  "https://www.pgc.pa.gov/Education/WildlifeNotesIndex/Pages/SnowshoeHare.aspx"]),
    dict(slug="aurora", style="premium", spec=AURORA,
         title="Why Northern Lights Are Green and Red 🌌 #shorts",
         description="Aurora colors come from oxygen and nitrogen glowing high in the sky! 🌌 Have you ever seen the northern lights? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #aurora",
         sources=["https://www.swpc.noaa.gov/content/aurora-tutorial",
                  "https://science.nasa.gov/sun/auroras",
                  "https://www.nps.gov/articles/-articles-aps-v8-i1-c9.htm"]),
    dict(slug="antarctica", style="premium", spec=ANTARCTICA,
         title="The Biggest Desert on Earth Is Frozen 🧊 #shorts",
         description="Deserts are defined by how little precipitation they get, so icy Antarctica is the largest desert on Earth! 🧊 Did you think it was the Sahara? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #antarctica",
         sources=["https://svs.gsfc.nasa.gov/11411/",
                  "https://www.guinnessworldrecords.com/world-records/largest-desert-(cold)",
                  "https://www.livescience.com/largest-desert-on-earth"]),
    dict(slug="peanut", style="premium", spec=PEANUT,
         title="Peanuts Aren't Actually Nuts 🥜 #shorts",
         description="Peanuts are legumes, related to peas and beans, and they grow underground! 🥜 Did you know this one? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #peanuts",
         sources=["https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/peanuts/",
                  "https://oklahoma.agclassroom.org/lessons/topic_peanuts",
                  "https://www.britannica.com/plant/peanut"]),
    dict(slug="narwhal", style="premium", spec=NARWHAL,
         title="A Narwhal's Tusk Is Actually a Tooth 🦷 #shorts",
         description="The narwhal's famous tusk is a spiral canine tooth that can grow about nine feet long! 🐋 What would you do with a nine-foot tooth? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #ocean #narwhal",
         sources=["https://www.fisheries.noaa.gov/species/narwhal",
                  "https://news.harvard.edu/gazette/story/2014/03/secrets-of-the-narwhal-tusk/",
                  "https://www.si.edu/stories/understanding-narwhals-smile"]),
]
