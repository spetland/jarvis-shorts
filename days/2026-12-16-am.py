"""Day file 2026-12-16-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-16-am/credits.json)."""
import os
DAY = "2026-12-16-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

CAMEL = dict(
    photos={"stand": P("ca4"), "face": P("ca3"), "rest": P("ca2")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Camel humps don't hold water.", hl={"WATER"},
             bg="stand", cam=((0.47, 0.45, 0.65), (0.47, 0.42, 0.5))),
        dict(voice="They're actually packed with fat, up to eighty pounds of it.", hl={"FAT"},
             bg="rest", cam=((0.55, 0.6, 1.0), (0.5, 0.55, 0.75))),
        dict(voice="When food runs short, camels burn that fat for energy.", hl={"ENERGY"},
             bg="face", cam=((0.5, 0.5, 1.0), (0.6, 0.5, 0.75))),
        dict(voice="As the fat gets used up, the hump shrinks and droops.", hl={"DROOPS"},
             bg="rest", cam=((0.45, 0.55, 0.7), (0.6, 0.55, 0.85))),
        dict(voice="And a thirsty camel can gulp thirty gallons of water in thirteen minutes!", hl={"THIRTY", "GALLONS"},
             bg="stand", cam=((0.47, 0.5, 1.0), (0.47, 0.45, 0.7))),
    ])

VENUS = dict(
    photos={"globe": P("ve1"), "map": P("ve3"), "surf": P("ve2")},
    music=1, particles="stars",
    scenes=[
        dict(voice="Mercury isn't the hottest planet.", hl={"HOTTEST"},
             bg="globe", cam=((0.5, 0.5, 0.8), (0.5, 0.5, 0.6))),
        dict(voice="Venus is, even though it's nearly twice as far from the Sun.", hl={"VENUS"},
             bg="map", cam=((0.5, 0.5, 1.0), (0.55, 0.5, 0.7))),
        dict(voice="Its thick carbon dioxide air traps heat like a giant greenhouse.", hl={"GREENHOUSE"},
             bg="surf", cam=((0.3, 0.5, 1.0), (0.7, 0.5, 1.0))),
        dict(voice="The surface stays around 870 degrees, day and night.", hl={"870"},
             bg="surf", cam=((0.6, 0.6, 0.8), (0.55, 0.6, 0.55))),
        dict(voice="That's hot enough to melt lead!", hl={"LEAD"},
             bg="globe", cam=((0.5, 0.5, 0.6), (0.5, 0.5, 0.9))),
    ])

NIAGARA = dict(
    photos={"air": P("ni2")},
    music=2, particles="bubbles",
    scenes=[
        dict(voice="Niagara Falls was once turned off.", hl={"OFF"},
             bg="air", cam=((0.4, 0.5, 1.0), (0.4, 0.52, 0.8))),
        dict(voice="In 1969, engineers shut off the American side of the falls.", hl={"1969"},
             bg="air", cam=((0.65, 0.4, 1.0), (0.45, 0.45, 1.0))),
        dict(voice="They piled nearly 28,000 tons of rock to block the river.", hl={"28,000"},
             bg="ocean"),
        dict(voice="All that water was sent over Canada's Horseshoe Falls instead.", hl={"CANADA'S"},
             bg="air", cam=((0.4, 0.5, 0.8), (0.35, 0.5, 0.6)), fx=["glints"]),
        dict(voice="Five months later, they turned the falls back on!", hl={"FIVE", "MONTHS"},
             bg="air", cam=((0.45, 0.5, 0.7), (0.5, 0.5, 1.0))),
    ])

OSTRICH = dict(
    photos={"head": P("os1"), "full": P("os4"), "coast": P("os3")},
    music=3, particles="dust",
    scenes=[
        dict(voice="An ostrich's eye is bigger than its brain.", hl={"BRAIN"},
             bg="head", cam=((0.48, 0.3, 0.75), (0.45, 0.25, 0.55))),
        dict(voice="Each eye is about two inches across, the largest of any land animal.", hl={"LARGEST"},
             bg="head", cam=((0.45, 0.25, 0.5), (0.4, 0.24, 0.4))),
        dict(voice="Its brain, by comparison, is only about the size of a walnut.", hl={"WALNUT"},
             bg="full", cam=((0.6, 0.5, 1.0), (0.62, 0.4, 0.75))),
        dict(voice="Scientists think that's about the biggest an eye can get and still see sharply!", hl={"BIGGEST"},
             bg="coast", cam=((0.4, 0.5, 1.0), (0.45, 0.5, 0.75)), fx=["glints"]),
    ])

WASHINGTON = dict(
    photos={"ridge": P("mw3"), "clouds": P("mw4")},
    music=0, particles="snow", hook_text="Mount Washington hit 231 mph winds",
    scenes=[
        dict(voice="Mount Washington once had 231 mile-per-hour winds.", hl={"231"},
             bg="ridge", cam=((0.5, 0.4, 0.75), (0.45, 0.38, 0.55))),
        dict(voice="The record gust ripped across this New Hampshire summit in April 1934.", hl={"1934"},
             bg="clouds", cam=((0.4, 0.5, 1.0), (0.6, 0.5, 1.0))),
        dict(voice="For over sixty years, it was the fastest wind ever measured on Earth.", hl={"FASTEST"},
             bg="ridge", cam=((0.3, 0.35, 0.7), (0.7, 0.35, 0.7))),
        dict(voice="Even today, the summit gets hurricane-force winds over a hundred days a year!", hl={"HURRICANE-FORCE"},
             bg="clouds", cam=((0.5, 0.5, 0.75), (0.5, 0.5, 1.0))),
    ])

SAHARA = dict(
    photos={"dune": P("sa5"), "space": P("sa1"), "art": P("sa4"), "ele": P("sa3")},
    music=1, particles="dust",
    scenes=[
        dict(voice="The Sahara used to be green.", hl={"GREEN"},
             bg="dune", cam=((0.5, 0.5, 0.8), (0.55, 0.5, 0.6))),
        dict(voice="About ten thousand years ago, it was covered in grass, lakes and rivers.", hl={"LAKES"},
             bg="space", cam=((0.3, 0.5, 1.0), (0.7, 0.5, 1.0))),
        dict(voice="Hippos, crocodiles and giraffes lived where sand dunes are today.", hl={"HIPPOS"},
             bg="dune", cam=((0.7, 0.5, 0.7), (0.4, 0.5, 0.9))),
        dict(voice="Ancient rock art there still shows those animals.", hl={"ROCK", "ART"},
             bg="art", cam=((0.35, 0.5, 1.0), (0.6, 0.45, 0.8))),
        dict(voice="Then a slow wobble in Earth's tilt dried it out about five thousand years ago.", hl={"WOBBLE"},
             bg="space", cam=((0.6, 0.5, 0.7), (0.5, 0.5, 1.0))),
    ])

CORE = dict(
    photos={"earth": P("ea1"), "earth2": P("ea2"), "lava": P("la1")},
    music=2, particles="stars", hook_text="Earth's core is Sun-surface hot",
    scenes=[
        dict(voice="Earth's core is as hot as the Sun's surface.", hl={"SUN'S"},
             bg="earth", cam=((0.5, 0.5, 0.8), (0.5, 0.5, 0.6))),
        dict(voice="Scientists estimate the inner core is around ten thousand degrees Fahrenheit.", hl={"TEN", "THOUSAND"},
             bg="lava", cam=((0.5, 0.75, 0.6), (0.55, 0.75, 0.45))),
        dict(voice="That's roughly the same temperature as the Sun's glowing surface.", hl={"SAME"},
             bg="sunset"),
        dict(voice="Yet the inner core is solid metal, because crushing pressure keeps it from melting!", hl={"SOLID"},
             bg="earth2", cam=((0.5, 0.5, 0.6), (0.5, 0.5, 0.9))),
    ])

CARROT = dict(
    photos={"pile": P("cr1"), "market": P("cr3"), "crates": P("cr2")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Carrots weren't always orange.", hl={"ORANGE"},
             bg="pile", cam=((0.5, 0.5, 0.7), (0.55, 0.55, 0.5))),
        dict(voice="The first farmed carrots, grown in Central Asia, were purple and yellow.", hl={"PURPLE", "YELLOW"},
             bg="market", cam=((0.5, 0.6, 1.0), (0.55, 0.6, 0.7))),
        dict(voice="Wild carrots were even paler, with thin white roots.", hl={"WHITE"},
             bg="crates", cam=((0.5, 0.6, 0.7), (0.5, 0.4, 0.7))),
        dict(voice="Orange carrots came later, as farmers in Europe bred their favorites.", hl={"EUROPE"},
             bg="pile", cam=((0.3, 0.5, 1.0), (0.6, 0.5, 0.8))),
        dict(voice="You can still find purple carrots at many stores today!", hl={"PURPLE"},
             bg="market", cam=((0.6, 0.5, 0.6), (0.5, 0.5, 0.9))),
    ])

VIDEOS = [
    dict(slug="camel", style="premium", spec=CAMEL,
         title="Camel Humps Don't Hold Water 🐪 #shorts",
         description="A camel's hump is a fat reserve, not a water tank, and a thirsty camel can drink about 30 gallons in 13 minutes! 🐪 Did you think it was water? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #camel",
         sources=["https://www.loc.gov/everyday-mysteries/zoology/item/how-much-water-does-a-camels-hump-hold/",
                  "https://www.nationalgeographic.com/animals/mammals/facts/arabian-camel",
                  "https://www.nhm.ac.uk/discover/how-do-camels-survive-in-deserts.html"]),
    dict(slug="venus", style="premium", spec=VENUS,
         title="Mercury Isn't the Hottest Planet 🔥 #shorts",
         description="Venus is the hottest planet: its thick CO2 atmosphere traps heat at around 870°F, hot enough to melt lead! 🔥 Would you have guessed Mercury? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #venus",
         sources=["https://science.nasa.gov/venus/facts/",
                  "https://spaceplace.nasa.gov/all-about-venus/"]),
    dict(slug="niagara", style="premium", spec=NIAGARA,
         title="Niagara Falls Was Once Turned Off 🌊 #shorts",
         description="In 1969 the U.S. Army Corps of Engineers dammed the American Falls and left them dry for about five months to study the rock! 🌊 Would you walk on the dry falls? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #history #niagarafalls",
         sources=["https://www.smithsonianmag.com/travel/when-niagara-falls-ran-dry-180972198/",
                  "https://www.dvidshub.net/news/printable/326866",
                  "https://www.mentalfloss.com/science/geology/when-niagara-falls-ran-dry"]),
    dict(slug="ostrich", style="premium", spec=OSTRICH,
         title="An Ostrich's Eye Is Bigger Than Its Brain 👀 #shorts",
         description="Ostrich eyes are about 2 inches (5 cm) across, the biggest of any land animal, and larger than their walnut-sized brain! 👀 What animal should we cover next? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #ostrich",
         sources=["https://www.guinnessworldrecords.com/world-records/516760-largest-eyes-for-a-land-animal",
                  "https://www.iflscience.com/the-largest-bird-on-earth-also-has-the-largest-eyes-of-any-land-animal-73982"]),
    dict(slug="mtwashington", style="premium", spec=WASHINGTON,
         title="This Mountain Had 231 MPH Winds 🌬️ #shorts",
         description="On April 12, 1934, Mount Washington in New Hampshire recorded a 231 mph gust, the world record until 1996! 🌬️ What's the windiest place you've been? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #weather #mountwashington",
         sources=["https://mountwashington.org/?p=9711",
                  "https://www.history.com/articles/strongest-wind-recorded-mount-washington",
                  "https://vlab.noaa.gov/web/nws-heritage/-/the-mount-washington-observatory"]),
    dict(slug="sahara", style="premium", spec=SAHARA,
         title="The Sahara Used to Be Green 🌿 #shorts",
         description="During the African Humid Period, roughly 11,000 to 5,000 years ago, the Sahara had grasslands, lakes, hippos and crocodiles! 🌿 Could it turn green again? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #sahara",
         sources=["https://www.nature.com/scitable/knowledge/library/green-sahara-african-humid-periods-paced-by-82884405/",
                  "https://ess.uci.edu/news/858",
                  "https://www.pbs.org/video/when-the-sahara-was-green-e5c086"]),
    dict(slug="earthcore", style="premium", spec=CORE,
         title="Earth's Core Is as Hot as the Sun's Surface 🌍 #shorts",
         description="Scientists estimate Earth's solid inner core is around 6,000°C (about 10,800°F), roughly as hot as the Sun's surface! 🌍 Did that surprise you? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #science #earth",
         sources=["https://www.smithsonianmag.com/smart-news/the-center-of-the-earth-is-as-hot-as-the-sun-43631207",
                  "https://www.livescience.com/planet-earth/geology/how-hot-is-earths-core"]),
    dict(slug="carrot", style="premium", spec=CARROT,
         title="Carrots Weren't Always Orange 🥕 #shorts",
         description="The first domesticated carrots were purple and yellow; orange carrots were bred later in Europe! 🥕 Have you ever tried a purple carrot? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #carrots",
         sources=["https://www.hort.purdue.edu/NEWCROP/pdfs/ch5102-carrot.pdf",
                  "https://askdruniverse.wsu.edu/2020/04/17/why-are-carrots-orange/"]),
]
