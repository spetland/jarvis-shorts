"""Day file 2026-12-15-am (morning batch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-15-am/credits.json)."""
import os
DAY = "2026-12-15-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

PLUTO = dict(
    photos={"a": P("pl1t"), "b": P("pl2t"), "c": P("pl3t")},
    music=2, particles="stars",
    scenes=[
        dict(voice="Pluto is smaller than America.", hl={"SMALLER"},
             bg="b", cam=((0.5, 0.5, 1.0), (0.5, 0.52, 0.8))),
        dict(voice="From edge to edge, it's only about fourteen hundred seventy miles wide.", hl={"FOURTEEN", "HUNDRED"},
             bg="a", cam=((0.5, 0.5, 0.75), (0.5, 0.5, 1.0))),
        dict(voice="That's roughly half the width of the United States.", hl={"HALF"},
             bg="c", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.85))),
        dict(voice="It's even smaller than our own Moon.", hl={"MOON"},
             bg="space"),
        dict(voice="And in 2015, a NASA probe spotted a giant heart on its surface!", hl={"HEART"},
             bg="b", cam=((0.5, 0.5, 1.0), (0.6, 0.56, 0.5))),
    ])

FLAMINGO = dict(
    photos={"solo": P("fl1"), "marsh": P("fl2"), "flock": P("fl3"), "wade": P("fl4")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Flamingos aren't born pink.", hl={"PINK"},
             bg="solo", cam=((0.42, 0.5, 1.0), (0.42, 0.45, 0.85))),
        dict(voice="Chicks hatch gray, and their pink comes entirely from what they eat.", hl={"GRAY", "EAT"},
             bg="wade", cam=((0.39, 0.55, 1.0), (0.39, 0.55, 0.8))),
        dict(voice="Algae and tiny brine shrimp are packed with pigments called carotenoids.", hl={"CAROTENOIDS"},
             bg="marsh", cam=((0.32, 0.55, 1.0), (0.32, 0.55, 0.8))),
        dict(voice="The birds load those pigments into every new feather they grow.", hl={"FEATHER"},
             bg="flock", cam=((0.4, 0.45, 1.0), (0.6, 0.45, 1.0))),
        dict(voice="Without that diet, a flamingo fades to pale pink or even white!", hl={"WHITE"},
             bg="solo", cam=((0.42, 0.45, 0.85), (0.42, 0.5, 1.0))),
    ])

DEATHVALLEY = dict(
    photos={"bad": P("dv3"), "zab": P("dv4")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Death Valley once hit 134 degrees.", hl={"134"},
             bg="zab", cam=((0.5, 0.6, 1.0), (0.5, 0.62, 0.8))),
        dict(voice="In July 1913, that set the world record for the hottest air ever measured.", hl={"RECORD"},
             bg="bad", cam=((0.3, 0.55, 1.0), (0.7, 0.55, 1.0))),
        dict(voice="Its lowest point, Badwater Basin, sits 282 feet below sea level.", hl={"BELOW"},
             bg="sunset"),
        dict(voice="Steep mountain walls trap the hot air, so it sinks back down and keeps baking.", hl={"TRAP"},
             bg="zab", cam=((0.35, 0.5, 0.85), (0.65, 0.5, 1.0))),
    ])

BAMBOO = dict(
    photos={"grove": P("bb3"), "forest": P("bb1"), "road": P("bb4")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Bamboo can grow 35 inches a day.", hl={"35", "INCHES"},
             bg="grove", cam=((0.5, 0.5, 0.75), (0.5, 0.35, 0.55))),
        dict(voice="It's actually a giant grass, and the fastest growing plant on Earth.", hl={"GRASS", "FASTEST"},
             bg="forest", cam=((0.5, 0.7, 0.6), (0.5, 0.3, 0.6))),
        dict(voice="Some species shoot up almost three feet in just twenty-four hours.", hl={"THREE", "FEET"},
             bg="grove", cam=((0.45, 0.8, 0.45), (0.5, 0.2, 0.45))),
        dict(voice="That's about an inch and a half every single hour.", hl={"HOUR"},
             bg="road", cam=((0.35, 0.5, 1.0), (0.65, 0.45, 1.0))),
        dict(voice="Stand still long enough, and you could almost watch it get taller!", hl={"WATCH"},
             bg="forest", cam=((0.5, 0.3, 0.8), (0.5, 0.6, 1.0))),
    ])

HONEY = dict(
    photos={"drip": P("hn5"), "frame": P("hn1"), "jars": P("hn4"), "comb": P("hn2")},
    music=2, particles="dust",
    scenes=[
        dict(voice="Honey basically never goes bad.", hl={"NEVER"},
             bg="drip", cam=((0.5, 0.5, 1.0), (0.5, 0.45, 0.8))),
        dict(voice="Archaeologists found honey in ancient Egyptian tombs that was still preserved.", hl={"EGYPTIAN"},
             bg="jars", cam=((0.72, 0.7, 1.0), (0.72, 0.72, 0.8))),
        dict(voice="Honey has so little water that germs simply can't survive in it.", hl={"WATER"},
             bg="frame", cam=((0.5, 0.3, 0.7), (0.5, 0.7, 0.7))),
        dict(voice="Bees also add an enzyme that makes a tiny bit of hydrogen peroxide.", hl={"ENZYME"},
             bg="comb", cam=((0.5, 0.5, 0.8), (0.5, 0.45, 0.5))),
        dict(voice="Just keep the lid on, because moisture is its only weakness!", hl={"LID"},
             bg="drip", cam=((0.4, 0.5, 0.85), (0.6, 0.5, 1.0))),
    ])

WOODPECKER = dict(
    photos={"a": P("wp3"), "b": P("wp2"), "c": P("wp1")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Woodpecker tongues wrap around their skulls.", hl={"SKULLS"},
             bg="a", cam=((0.52, 0.5, 1.0), (0.52, 0.45, 0.75))),
        dict(voice="When pulled back, the tongue's bony support loops all the way around the back of its head.", hl={"LOOPS"},
             bg="b", cam=((0.45, 0.5, 1.0), (0.46, 0.45, 0.75))),
        dict(voice="That lets a Northern Flicker stick its tongue two inches past its beak.", hl={"TWO", "INCHES"},
             bg="c", cam=((0.58, 0.55, 1.0), (0.55, 0.55, 0.75))),
        dict(voice="It's like a measuring tape coiled up inside its skull.", hl={"MEASURING", "TAPE"},
             bg="b", cam=((0.46, 0.45, 0.75), (0.45, 0.5, 1.0))),
        dict(voice="Many woodpeckers have barbed tongue tips that spear bugs hiding deep in tree bark!", hl={"BARBED"},
             bg="a", cam=((0.52, 0.45, 0.75), (0.5, 0.5, 1.0))),
    ])

STONEHENGE = dict(
    photos={"sun": P("sh1"), "paint": P("sh2")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Stonehenge stones traveled 150 miles.", hl={"150"},
             bg="sun", cam=((0.62, 0.6, 1.0), (0.62, 0.62, 0.75))),
        dict(voice="Its smaller bluestones came all the way from the Preseli Hills in Wales.", hl={"WALES"},
             bg="paint", cam=((0.4, 0.55, 1.0), (0.38, 0.57, 0.75))),
        dict(voice="Each weighs a few tons, and people hauled them there thousands of years ago.", hl={"TONS"},
             bg="sun", cam=((0.35, 0.5, 1.0), (0.62, 0.55, 1.0))),
        dict(voice="And at the winter solstice, next week, the setting Sun lines up with its stones!", hl={"SOLSTICE"},
             bg="sun", cam=((0.62, 0.6, 0.8), (0.3, 0.5, 1.0))),
    ])

RAINBOW = dict(
    photos={"wheel": P("rb3"), "sky": P("rb5"), "marsh": P("rb4")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Rainbows are actually full circles.", hl={"CIRCLES"},
             bg="wheel", cam=((0.5, 0.4, 1.0), (0.5, 0.35, 0.85))),
        dict(voice="Sunlight bends inside raindrops and bounces back toward you at one special angle.", hl={"ANGLE"},
             bg="sky", cam=((0.55, 0.45, 1.0), (0.6, 0.4, 0.8)), fx=["rays"]),
        dict(voice="Drops at that angle light up a ring opposite the Sun.", hl={"RING"},
             bg="marsh", cam=((0.45, 0.5, 1.0), (0.6, 0.45, 1.0))),
        dict(voice="From the ground, the horizon cuts off the bottom half.", hl={"HORIZON"},
             bg="wheel", cam=((0.5, 0.6, 0.85), (0.5, 0.5, 1.0))),
        dict(voice="But from an airplane, you can sometimes see the whole circle!", hl={"WHOLE"},
             bg="sky", cam=((0.6, 0.4, 0.8), (0.5, 0.5, 1.0))),
    ])

VIDEOS = [
    dict(slug="pluto", style="premium", spec=PLUTO,
         title="Pluto Is Smaller Than America 🪐 #shorts",
         description="Pluto is only about 1,470 miles wide, roughly half the width of the U.S. and smaller than our Moon! 🪐 Did you know that? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #pluto",
         sources=["https://science.nasa.gov/dwarf-planets/pluto/facts/",
                  "https://www.nasa.gov/solar-system/how-big-is-pluto-new-horizons-settles-decades-long-debate/",
                  "https://www.nasa.gov/news-release/nasas-new-horizons-discovers-frozen-plains-in-the-heart-of-plutos-heart"]),
    dict(slug="flamingo", style="premium", spec=FLAMINGO,
         title="Flamingos Aren't Born Pink 🦩 #shorts",
         description="Flamingo chicks hatch gray. The pink comes from carotenoids in the algae and shrimp they eat! 🦩 What color would you be? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #flamingo",
         sources=["https://www.livescience.com/32968-why-are-flamingos-pink.html",
                  "https://www.smithsonianmag.com/science-nature/for-some-species-you-really-are-what-you-eat-40747423/",
                  "https://utmsi.utexas.edu/science-and-the-sea/radio-program/seeing-red/"]),
    dict(slug="deathvalley", style="premium", spec=DEATHVALLEY,
         title="Death Valley Once Hit 134 Degrees 🔥 #shorts",
         description="The world's hottest recorded air temperature, 134°F, was measured in Death Valley in 1913! 🔥 Could you handle that heat? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #weather #deathvalley",
         sources=["https://www.nps.gov/deva/learn/nature/weather-and-climate.htm",
                  "https://www.nps.gov/deva/planyourvisit/weather.htm"]),
    dict(slug="bamboo", style="premium", spec=BAMBOO,
         title="Bamboo Can Grow 35 Inches in a Day 🎋 #shorts",
         description="Some bamboo species grow up to 91 cm (35 in) in a single day, the fastest-growing plant on Earth! 🎋 Could you watch it grow? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #plants #bamboo",
         sources=["https://www.guinnessworldrecords.com/world-records/fastest-growing-plant",
                  "https://www.discoverwildlife.com/plant-facts/fastest-growing-plant"]),
    dict(slug="honey", style="premium", spec=HONEY,
         title="Honey Basically Never Goes Bad 🍯 #shorts",
         description="Honey found in ancient Egyptian tombs was still preserved after thousands of years! 🍯 How long has your honey been in the pantry? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #honey",
         sources=["https://www.smithsonianmag.com/science-nature/the-science-behind-honeys-eternal-shelf-life-1218690/",
                  "https://askdruniverse.wsu.edu/2022/10/07/honey-last-forever/"]),
    dict(slug="woodpecker", style="premium", spec=WOODPECKER,
         title="Woodpecker Tongues Wrap Around Their Skulls 🐦 #shorts",
         description="A woodpecker's tongue is supported by bones that loop around the back of its skull! 🐦 Have you ever seen one up close? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #birds #woodpecker",
         sources=["https://abcbirds.org/blog21/woodpecker-tongues/",
                  "https://asknature.org/strategy/bone-protects-brain-from-injury",
                  "https://tpwd.texas.gov/publications/nonpwdpubs/introducing_birds/woodpeckers",
                  "https://blog.lauraerickson.com/2014/12/more-about-bird-tongues-than-normal.html"]),
]

VIDEOS.append(
    dict(slug="stonehenge", style="premium", spec=STONEHENGE,
         title="Stonehenge's Stones Traveled 150 Miles 🌅 #shorts",
         description="Stonehenge's bluestones were brought from the Preseli Hills in Wales, about 150 miles away, and the monument lines up with the winter solstice sunset! 🌅 How do you think they moved them? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #history #stonehenge",
         sources=["https://www.english-heritage.org.uk/visit/places/stonehenge/history-and-stories/",
                  "https://www.english-heritage.org.uk/visit/places/stonehenge/things-to-do/stone-circle/celestial-stonehenge/",
                  "https://www.ucl.ac.uk/news/2024/dec/stonehenge-may-have-been-built-unify-people-ancient-britain"]))

VIDEOS.append(
    dict(slug="rainbow", style="premium", spec=RAINBOW,
         title="Rainbows Are Actually Full Circles 🌈 #shorts",
         description="A rainbow is really a full circle. The ground just hides the bottom half, but from an airplane you can sometimes see the whole ring! 🌈 Have you ever seen one? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #science #rainbow",
         sources=["https://scijinks.gov/rainbow/",
                  "https://www.metoffice.gov.uk/learning/rainbows/full-circle-rainbow"]))
