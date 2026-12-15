"""Day file 2026-12-15-pm (noon batch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-15-pm/credits.json)."""
import os
DAY = "2026-12-15-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

KOALA = dict(
    photos={"close": P("ko3"), "tree": P("ko1")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Koalas have fingerprints just like ours.", hl={"FINGERPRINTS"},
             bg="close", cam=((0.5, 0.45, 0.8), (0.5, 0.4, 0.62))),
        dict(voice="Even under a microscope, experts can barely tell them apart.", hl={"MICROSCOPE"},
             bg="tree", cam=((0.5, 0.55, 1.0), (0.6, 0.55, 0.7))),
        dict(voice="Their cousins, kangaroos and wombats, don't have fingerprints at all.", hl={"KANGAROOS", "WOMBATS"},
             bg="tree", cam=((0.5, 0.4, 0.75), (0.45, 0.6, 0.9))),
        dict(voice="Scientists think the ridges help koalas grip eucalyptus branches and leaves!", hl={"GRIP"},
             bg="close", cam=((0.25, 0.6, 0.6), (0.35, 0.55, 0.75))),
    ])

NEPTUNE = dict(
    photos={"full": P("nep1"), "spot": P("nep2")},
    music=0, particles="stars",
    scenes=[
        dict(voice="Neptune has supersonic winds.", hl={"SUPERSONIC"},
             bg="full", cam=((0.5, 0.5, 0.8), (0.5, 0.5, 0.62))),
        dict(voice="High in its clouds, winds can blow faster than eleven hundred miles per hour.", hl={"ELEVEN", "HUNDRED"},
             bg="spot", cam=((0.42, 0.4, 0.6), (0.48, 0.4, 0.42))),
        dict(voice="That's about one and a half times the speed of sound.", hl={"SOUND"},
             bg="space"),
        dict(voice="Voyager 2 is the only spacecraft ever to visit it, back in 1989!", hl={"VOYAGER"},
             bg="spot", cam=((0.4, 0.55, 0.55), (0.55, 0.45, 0.5))),
    ])

STARFISH = dict(
    photos={"rock": P("star2"), "close": P("star1"), "mass": P("star3")},
    music=2, particles="bubbles",
    scenes=[
        dict(voice="Starfish aren't actually fish.", hl={"FISH"},
             bg="close", cam=((0.5, 0.45, 0.75), (0.48, 0.42, 0.6))),
        dict(voice="They have no gills, no scales, and no fins at all.", hl={"GILLS", "SCALES", "FINS"},
             bg="rock", cam=((0.5, 0.4, 1.0), (0.5, 0.4, 0.8))),
        dict(voice="Instead of blood, seawater flows through tubes inside their bodies.", hl={"SEAWATER"},
             bg="close", cam=((0.35, 0.5, 0.6), (0.6, 0.35, 0.55))),
        dict(voice="They creep along on tiny tube feet underneath their arms.", hl={"TUBE", "FEET"},
             bg="mass", cam=((0.3, 0.6, 0.7), (0.7, 0.6, 0.7))),
        dict(voice="And many sea stars can regrow an arm if they lose one!", hl={"REGROW"},
             bg="rock", cam=((0.5, 0.35, 0.7), (0.5, 0.45, 0.95))),
    ])

WHALE = dict(
    photos={"top": P("wh2"), "blow": P("wh1")},
    music=3, particles="bubbles",
    scenes=[
        dict(voice="A blue whale's tongue weighs four tons.", hl={"TONGUE", "FOUR"},
             hook_text="A Blue Whale's Tongue Weighs 4 Tons",
             bg="blow", cam=((0.55, 0.45, 0.75), (0.5, 0.5, 0.58))),
        dict(voice="That's about as heavy as an entire elephant.", hl={"ELEPHANT"},
             bg="top", cam=((0.3, 0.45, 1.0), (0.6, 0.55, 1.0))),
        dict(voice="Blue whales are the largest animals known to have ever lived.", hl={"LARGEST"},
             bg="blow", cam=((0.4, 0.6, 0.6), (0.6, 0.35, 0.7))),
        dict(voice="They can grow around a hundred feet long, longer than a basketball court.", hl={"HUNDRED"},
             bg="ocean"),
        dict(voice="And a blue whale's heart alone weighs about as much as a piano!", hl={"HEART", "PIANO"},
             bg="top", cam=((0.6, 0.6, 1.0), (0.45, 0.45, 0.9))),
    ])

BUTTERFLY = dict(
    photos={"monarch": P("bf3"), "milkweed": P("bf1"), "other": P("bf2")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Butterflies taste with their feet.", hl={"FEET"},
             bg="monarch", cam=((0.5, 0.42, 0.7), (0.45, 0.48, 0.55))),
        dict(voice="Their feet are covered in special taste sensors called chemoreceptors.", hl={"TASTE", "SENSORS"},
             bg="milkweed", cam=((0.55, 0.5, 0.65), (0.6, 0.45, 0.5))),
        dict(voice="So they can taste a plant just by standing on it.", hl={"STANDING"},
             bg="monarch", cam=((0.45, 0.55, 0.55), (0.5, 0.5, 0.75))),
        dict(voice="Mother butterflies use this to find the right plants for their caterpillars.", hl={"CATERPILLARS"},
             bg="milkweed", cam=((0.3, 0.5, 0.9), (0.6, 0.5, 0.7))),
        dict(voice="Scientists first proved it with experiments more than a hundred years ago!", hl={"HUNDRED"},
             bg="other", cam=((0.5, 0.5, 0.7), (0.47, 0.5, 0.5))),
    ])

EIFFEL = dict(
    photos={"front": P("ei1"), "below": P("ei2"), "park": P("ei3")},
    music=1, particles="dust",
    scenes=[
        dict(voice="The Eiffel Tower moves with the Sun.", hl={"SUN"},
             bg="front", cam=((0.5, 0.45, 0.8), (0.5, 0.4, 0.65))),
        dict(voice="Sunlight heats one side, so the iron there expands a little.", hl={"EXPANDS"},
             bg="below", cam=((0.5, 0.5, 0.8), (0.5, 0.35, 0.6))),
        dict(voice="That makes the whole tower lean slightly away from the Sun.", hl={"LEAN"},
             bg="front", cam=((0.5, 0.3, 0.55), (0.5, 0.6, 0.8))),
        dict(voice="On a sunny day, its top traces a curve about six inches wide.", hl={"SIX", "INCHES"},
             bg="park", cam=((0.55, 0.3, 0.45), (0.55, 0.38, 0.55))),
        dict(voice="And in summer heat, it even grows a few millimeters taller!", hl={"TALLER"},
             bg="below", cam=((0.5, 0.3, 0.55), (0.5, 0.5, 0.9))),
    ])

HAIL = dict(
    photos={"cup": P("hail2"), "field": P("hail3")},
    music=2, particles="snow",
    scenes=[
        dict(voice="America's biggest hailstone weighed almost two pounds.", hl={"TWO", "POUNDS"},
             hook_text="America's Biggest Hailstone Weighed 2 Pounds",
             bg="field", cam=((0.5, 0.78, 0.55), (0.5, 0.72, 0.42)), fx=["glints"]),
        dict(voice="It fell in South Dakota in 2010.", hl={"SOUTH", "DAKOTA"},
             bg="cup", cam=((0.42, 0.45, 1.0), (0.42, 0.45, 0.9)), fx=["glints"]),
        dict(voice="It measured eight inches across, about the size of a volleyball.", hl={"EIGHT", "INCHES"},
             bg="field", cam=((0.3, 0.6, 0.8), (0.7, 0.6, 0.8)), fx=["glints"]),
        dict(voice="Hail forms when storm updrafts carry raindrops high into freezing air.", hl={"UPDRAFTS"},
             bg="ice"),
        dict(voice="Stronger updrafts let hailstones grow even bigger!", hl={"BIGGER"},
             bg="field", cam=((0.5, 0.75, 0.5), (0.5, 0.6, 0.8)), fx=["glints"]),
    ])

PINEAPPLE = dict(
    photos={"plant": P("pa5"), "field": P("pa6"), "tall": P("pa4"), "ripe": P("pa2")},
    music=3, particles="dust",
    scenes=[
        dict(voice="A pineapple takes two years to grow.", hl={"TWO", "YEARS"},
             bg="plant", cam=((0.5, 0.55, 0.75), (0.5, 0.58, 0.6))),
        dict(voice="Each plant usually makes just one main pineapple at a time.", hl={"ONE"},
             bg="field", cam=((0.45, 0.5, 0.8), (0.48, 0.5, 0.6))),
        dict(voice="And that pineapple is really many little flowers fused together.", hl={"FLOWERS"},
             bg="plant", cam=((0.5, 0.65, 0.5), (0.5, 0.55, 0.42))),
        dict(voice="Each bumpy scale on its skin started out as a separate flower.", hl={"SCALE"},
             bg="ripe", cam=((0.45, 0.45, 0.6), (0.48, 0.5, 0.42))),
        dict(voice="So every pineapple is actually a bunch of berries stuck together!", hl={"BERRIES"},
             bg="tall", cam=((0.45, 0.5, 0.8), (0.42, 0.6, 0.6))),
    ])

VIDEOS = [
    dict(slug="koala", style="premium", spec=KOALA,
         title="Koalas Have Fingerprints Like Ours 🐨 #shorts",
         description="Koala fingerprints are so human-like they're hard to tell apart, even under a microscope! 🐨 Did you know that? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #koala",
         sources=["https://www.pbs.org/wgbh/nova/article/koala-fingerprints",
                  "https://www.livescience.com/14007-koalas-human-fingerprints.html",
                  "https://digital.library.adelaide.edu.au/items/ad4f9181-6877-4d5b-bcf9-55a0446bd65b/full"]),
    dict(slug="neptune", style="premium", spec=NEPTUNE,
         title="Neptune Has Supersonic Winds 🌪️ #shorts",
         description="Winds on Neptune can top 1,100 mph, about 1.5 times the speed of sound! 🌪️ Which planet should we cover next? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #neptune",
         sources=["https://svs.gsfc.nasa.gov/11349",
                  "https://science.nasa.gov/neptune/facts",
                  "https://coolcosmos.ipac.caltech.edu/ask/202-Which-planet-has-the-strongest-winds"]),
    dict(slug="starfish", style="premium", spec=STARFISH,
         title="Starfish Aren't Actually Fish ⭐ #shorts",
         description="Sea stars have no gills, scales, fins, or even blood. Seawater flows through them instead! ⭐ Have you ever touched one? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #ocean #starfish",
         sources=["https://oceanservice.noaa.gov/facts/starfish.html",
                  "https://ocean.si.edu/ocean-life/invertebrates/echinoderms"]),
    dict(slug="bluewhale", style="premium", spec=WHALE,
         title="A Blue Whale's Tongue Weighs 4 Tons 🐋 #shorts",
         description="A blue whale's tongue can weigh about as much as an elephant! 🐋 What's the biggest animal you've seen? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #ocean #bluewhale",
         sources=["https://www.guinnessworldrecords.com/world-records/83817-heaviest-tongue",
                  "https://www.nationalgeographic.com/animals/mammals/facts/blue-whale",
                  "https://www.fisheries.noaa.gov/feature-story/big-hearted-blue-whale"]),
    dict(slug="butterfly", style="premium", spec=BUTTERFLY,
         title="Butterflies Taste With Their Feet 🦋 #shorts",
         description="Butterflies have taste sensors on their feet, so they can taste a plant just by landing on it! 🦋 What would you taste first? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #insects #butterfly",
         sources=["https://carleton.ca/biology/cu-faq/do-butterflies-really-taste-through-their-feet/",
                  "https://news.wsu.edu/news/2026/07/23/dr-universe-explains-how-butterflies-taste-with-their-feet/",
                  "https://www.scienceabc.com/nature/how-do-butterflies-taste-and-eat-their-food.html"]),
    dict(slug="eiffel", style="premium", spec=EIFFEL,
         title="The Eiffel Tower Moves With the Sun 🗼 #shorts",
         description="The Sun heats one side of the Eiffel Tower, so it leans slightly away and its top traces a 6-inch curve! 🗼 Would you climb it? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #science #eiffeltower",
         sources=["https://www.toureiffel.paris/en/news/history-and-culture/why-does-eiffel-tower-change-size"]),
    dict(slug="hail", style="premium", spec=HAIL,
         title="America's Biggest Hailstone Weighed 2 Pounds 🧊 #shorts",
         description="The U.S. record hailstone fell in Vivian, South Dakota in 2010: 8 inches wide and almost 2 pounds! 🧊 What's the biggest hail you've seen? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #weather #hail",
         sources=["https://www.weather.gov/abr/vivianhailstone",
                  "https://www.ncdc.noaa.gov/monitoring-content/extremes/ncec/reports/vivian-hailstone-final.pdf",
                  "https://www.nssl.noaa.gov/education/svrwx101/hail/"]),
    dict(slug="pineapple", style="premium", spec=PINEAPPLE,
         title="A Pineapple Takes 2 Years to Grow 🍍 #shorts",
         description="Pineapples take about two years to grow, and each one is many flowers fused into one fruit! 🍍 Do you like pineapple on pizza? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #pineapple",
         sources=["https://ask.ifas.ufl.edu/publication/mg055",
                  "https://extension.usu.edu/createbetterhealth/blog/arepineapplesberries",
                  "https://conservatory.cals.cornell.edu/plants/ananas-comosus"]),
]
