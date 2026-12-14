"""Day file 2026-12-14-pm (noon batch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-14-pm/credits.json)."""
import os
DAY = "2026-12-14-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

GIRAFFE = dict(
    photos={"head": P("gi4"), "solo": P("gi1"), "pair": P("gi2")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Giraffe necks have only seven bones.", hl={"SEVEN"},
             bg="head", cam=((0.45, 0.4, 0.75), (0.45, 0.45, 0.6))),
        dict(voice="That's the exact same number as in your neck, and in almost every other mammal's.", hl={"SAME"},
             bg="solo", cam=((0.6, 0.45, 0.8), (0.6, 0.4, 0.55))),
        dict(voice="The trick is size: each giraffe neck bone can be over ten inches long.", hl={"TEN", "INCHES"},
             bg="head", cam=((0.4, 0.3, 0.5), (0.55, 0.75, 0.5))),
        dict(voice="So that giant neck comes from stretched-out bones, not from extra ones!", hl={"STRETCHED"},
             bg="pair", cam=((0.62, 0.45, 0.45), (0.6, 0.5, 0.95))),
    ])

OLYMPUS = dict(
    photos={"viking": P("om1"), "relief": P("om2")},
    music=2, particles="stars",
    scenes=[
        dict(voice="Mars has a triple-Everest volcano.", hl={"TRIPLE-EVEREST"},
             bg="viking", cam=((0.5, 0.55, 0.75), (0.5, 0.55, 0.55))),
        dict(voice="It's called Olympus Mons, the tallest volcano in the whole solar system.", hl={"OLYMPUS", "MONS"},
             bg="relief", cam=((0.5, 0.5, 1.0), (0.5, 0.48, 0.6))),
        dict(voice="It rises about sixteen miles above the plains around it.", hl={"SIXTEEN"},
             bg="viking", cam=((0.48, 0.52, 0.35), (0.48, 0.55, 0.7))),
        dict(voice="And it's so wide, it stretches about three hundred seventy miles across!", hl={"WIDE"},
             bg="relief", cam=((0.25, 0.5, 0.6), (0.75, 0.5, 0.6))),
    ])

CINNAMON = dict(
    photos={"bark": P("ci7"), "leaves": P("ci4"), "flowers": P("ci5")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Cinnamon is actually tree bark.", hl={"BARK"},
             bg="bark", cam=((0.5, 0.45, 0.75), (0.5, 0.5, 0.55))),
        dict(voice="The spice comes from the inner bark of Cinnamomum trees.", hl={"INNER", "BARK"},
             bg="leaves", cam=((0.4, 0.5, 0.8), (0.45, 0.45, 0.55))),
        dict(voice="Workers peel off thin strips of bark while it's still wet.", hl={"PEEL"},
             bg="bark", cam=((0.45, 0.3, 0.5), (0.55, 0.65, 0.5))),
        dict(voice="As the strips dry, they curl up into rolls called quills.", hl={"QUILLS"},
             bg="flowers", cam=((0.55, 0.4, 0.5), (0.5, 0.45, 0.8))),
        dict(voice="So every cinnamon stick is a little scroll of tree bark!", hl={"SCROLL"},
             bg="bark", cam=((0.5, 0.5, 0.5), (0.5, 0.5, 0.9))),
    ])

PENGUIN = dict(
    photos={"family": P("pe1"), "dad": P("pe3"), "pair": P("pe4")},
    music=1, particles="snow",
    scenes=[
        dict(voice="Penguin dads fast for two months.", hl={"TWO", "MONTHS"},
             bg="dad", cam=((0.5, 0.5, 0.75), (0.45, 0.55, 0.6)), fx=["glints"]),
        dict(voice="Emperor penguin fathers balance their egg on their feet through the Antarctic winter.", hl={"FEET"},
             bg="pair", cam=((0.55, 0.6, 0.7), (0.6, 0.8, 0.45)), fx=["glints"]),
        dict(voice="A feathered flap called a brood pouch keeps it warm, and they eat nothing.", hl={"NOTHING"},
             bg="family", cam=((0.45, 0.6, 0.6), (0.45, 0.75, 0.45)), fx=["glints"]),
        dict(voice="By the time mom returns, a dad can lose almost half his weight!", hl={"HALF"},
             bg="dad", cam=((0.3, 0.75, 0.5), (0.5, 0.5, 0.95)), fx=["glints"]),
    ])

DEADSEA = dict(
    photos={"shore": P("ds1"), "salt": P("ds3")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Nobody sinks in the Dead Sea.", hl={"SINKS"},
             bg="shore", cam=((0.4, 0.6, 0.75), (0.45, 0.6, 0.55)), fx=["glints"]),
        dict(voice="Its water is about nine times saltier than the ocean.", hl={"NINE"},
             bg="salt", cam=((0.5, 0.5, 0.8), (0.45, 0.5, 0.5)), fx=["glints"]),
        dict(voice="All that salt makes the water so dense, people float like corks.", hl={"FLOAT"},
             bg="shore", cam=((0.3, 0.7, 0.5), (0.6, 0.6, 0.6)), fx=["glints"]),
        dict(voice="Its shore is the lowest land on Earth, about fourteen hundred feet below sea level.", hl={"LOWEST"},
             bg="shore", cam=((0.75, 0.35, 0.5), (0.5, 0.5, 0.95))),
        dict(voice="Water only leaves by evaporating, so the salt piles up!", hl={"SALT"},
             bg="salt", cam=((0.3, 0.4, 0.45), (0.6, 0.6, 0.6)), fx=["glints"]),
    ])

SOLSTICE = dict(
    photos={"sun": P("so2"), "earth": P("gw4"), "peaks": P("so3")},
    music=2, particles="snow",
    scenes=[
        dict(voice="Next Monday is the shortest day.", hl={"SHORTEST"},
             bg="sun", cam=((0.55, 0.45, 0.75), (0.58, 0.45, 0.55)), fx=["glints"]),
        dict(voice="On December twenty first, the North Pole tilts farthest from the Sun.", hl={"TILTS"},
             bg="earth", cam=((0.5, 0.5, 1.0), (0.5, 0.4, 0.65))),
        dict(voice="So the Northern Hemisphere gets its fewest hours of daylight all year.", hl={"FEWEST"},
             bg="peaks", cam=((0.35, 0.45, 0.6), (0.7, 0.4, 0.6)), fx=["glints"]),
        dict(voice="But in Australia, it's the longest day of the year!", hl={"LONGEST"},
             bg="earth", cam=((0.6, 0.7, 0.5), (0.5, 0.5, 0.9))),
        dict(voice="And after the solstice, our days start getting longer again.", hl={"LONGER"},
             bg="sun", cam=((0.6, 0.45, 0.45), (0.5, 0.5, 0.95)), fx=["glints"]),
    ])

GREATWALL = dict(
    photos={"wall": P("gw2"), "earth": P("gw4")},
    music=3, particles="dust",
    scenes=[
        dict(voice="The Great Wall isn't visible from space.", hl={"ISN'T"},
             bg="wall", cam=((0.35, 0.55, 0.75), (0.4, 0.55, 0.55))),
        dict(voice="It's a famous myth, but from orbit the wall is generally invisible to the naked eye.", hl={"MYTH"},
             bg="earth", cam=((0.5, 0.5, 1.0), (0.5, 0.3, 0.55))),
        dict(voice="It's incredibly long, but narrow, and blends in with the land around it.", hl={"NARROW"},
             bg="wall", cam=((0.2, 0.5, 0.6), (0.6, 0.45, 0.6))),
        dict(voice="And from the Moon? NASA says it's definitely not visible!", hl={"MOON"},
             bg="earth", cam=((0.5, 0.5, 0.5), (0.5, 0.5, 1.0))),
    ])

HIPPO = dict(
    photos={"pair": P("hi1"), "mud": P("hi4")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Hippos make their own sunscreen.", hl={"SUNSCREEN"},
             bg="pair", cam=((0.6, 0.55, 0.7), (0.62, 0.55, 0.5))),
        dict(voice="Their skin oozes a fluid that turns red, so people nicknamed it blood sweat.", hl={"BLOOD", "SWEAT"},
             bg="mud", cam=((0.55, 0.7, 1.0), (0.6, 0.72, 0.85))),
        dict(voice="But it's not blood or sweat, it's a red and orange pigment.", hl={"PIGMENT"},
             bg="pair", cam=((0.4, 0.6, 0.45), (0.75, 0.6, 0.45))),
        dict(voice="Scientists found the pigment absorbs ultraviolet light, and it even blocks some germs!", hl={"ULTRAVIOLET", "GERMS"},
             bg="mud", cam=((0.6, 0.72, 0.85), (0.5, 0.5, 1.0))),
    ])

VIDEOS = [
    dict(slug="giraffe", style="premium", spec=GIRAFFE,
         title="Giraffe Necks Have Only 7 Bones 🦒 #shorts",
         description="A giraffe's neck has 7 vertebrae, the same as yours! Each one is just super long. 🦒 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #giraffe",
         sources=["https://www.sciencenews.org/blog/wild-things/how-giraffe-got-its-long-neck",
                  "https://www.pbs.org/wnet/nature/giraffes-africas-gentle-giants-giraffe-anatomy-101/14605",
                  "https://www.nationalgeographic.com/science/article/how-giraffes-became-winners-by-a-neck"]),
    dict(slug="olympusmons", style="premium", spec=OLYMPUS,
         title="Mars Has a Volcano 3x Taller Than Everest 🌋 #shorts",
         description="Olympus Mons on Mars rises about 16 miles high, roughly three times taller than Mount Everest! 🌋 Would you climb it? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #mars",
         sources=["https://science.nasa.gov/photojournal/pj-olympus-mons-26/",
                  "https://space.com/20133-olympus-mons-giant-mountain-of-mars.html"]),
    dict(slug="cinnamon", style="premium", spec=CINNAMON,
         title="Cinnamon Is Actually Tree Bark 🌳 #shorts",
         description="Cinnamon sticks are rolled-up strips of inner tree bark called quills! 🌳 What's your favorite cinnamon treat? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #cinnamon",
         sources=["https://uaex.uada.edu/yard-garden/resource-library/plant-week/Cinnamomum-cassia-Cinnamon-09-08-2017.aspx",
                  "https://www.purdue.edu/hla/sites/yardandgarden/spice-up-your-holidays/",
                  "https://artsandculture.google.com/story/kAXRSnzkmCo2rQ"]),
    dict(slug="penguin", style="premium", spec=PENGUIN,
         title="Penguin Dads Don't Eat for 2 Months 🐧 #shorts",
         description="Emperor penguin dads keep their egg warm on their feet all winter and eat nothing for about two months! 🐧 Tag a great dad! Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #penguins",
         sources=["https://www.nationalgeographic.com/animals/birds/facts/emperor-penguin",
                  "https://www.antarctica.gov.au/about-antarctica/animals/penguins/emperor-penguin/breeding-cycle/",
                  "https://www.wwf.org.uk/node/35036"]),
    dict(slug="deadsea", style="premium", spec=DEADSEA,
         title="You Can't Sink in the Dead Sea 🌊 #shorts",
         description="The Dead Sea is about 9 times saltier than the ocean, so you float like a cork! 🌊 Would you try it? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #deadsea",
         sources=["https://www.livescience.com/56047-why-is-dead-sea-so-salty.html",
                  "https://www.livescience.com/planet-earth/geology/whats-earths-lowest-point-on-land"]),
    dict(slug="solstice", style="premium", spec=SOLSTICE,
         title="The Shortest Day of the Year Is Coming ☀️ #shorts",
         description="The winter solstice is Monday, December 21: the shortest day of the year in the Northern Hemisphere, and the longest in Australia! ☀️ Do you like short winter days? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #science #wintersolstice",
         sources=["https://www.rmg.co.uk/stories/time/when-winter-solstice-shortest-day",
                  "https://www.almanac.com/winter-solstice",
                  "https://earthsky.org/astronomy-essentials/everything-you-need-to-know-december-solstice/"]),
    dict(slug="greatwall", style="premium", spec=GREATWALL,
         title="You Can't See the Great Wall From Space 🚀 #shorts",
         description="It's a famous myth! The Great Wall is generally not visible to the naked eye from orbit, and never from the Moon. 🚀 Did you believe it? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #history #greatwall",
         sources=["https://www.nasa.gov/wp-content/uploads/static/history/PDFs/great_wall_less_great_from_space.pdf",
                  "https://www.scientificamerican.com/article/no-you-cant-see-the-great-wall-of-china-from-space/"]),
    dict(slug="hippo", style="premium", spec=HIPPO,
         title="Hippos Make Their Own Sunscreen 🦛 #shorts",
         description="Hippo 'blood sweat' is really a red and orange pigment that absorbs UV light and fights some bacteria! 🦛 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #hippo",
         sources=["https://www.nature.com/news/2004/040524/full/news040524-7.html",
                  "https://www.sciencenews.org/article/red-sweat-hippo-skin-oozes-antibiotic-sunscreen"]),
]
