"""Extra batch for 2026-12-12 (x2, current voice af_heart)."""
import os
DAY = "2026-12-12-x2"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

MARS = dict(
    photos={"m1": P("mr1")},
    music=3, particles="stars",
    scenes=[
        dict(voice="Sunsets on Mars are blue.", hl={"BLUE"},
             bg="m1", cam=((0.35, 0.45, 1.0), (0.35, 0.4, 0.7)), fx=["glints"]),
        dict(voice="NASA's Curiosity rover photographed this one in twenty fifteen.", hl={"CURIOSITY"},
             bg="m1", cam=((0.35, 0.4, 0.6), (0.35, 0.38, 0.42))),
        dict(voice="On Earth, air scatters blue light away, so our sunsets glow red and orange.", hl={"RED"},
             bg="sunset"),
        dict(voice="But Mars has fine dust floating in its thin air.", hl={"DUST"},
             bg="m1", cam=((0.3, 0.3, 0.8), (0.4, 0.45, 0.8))),
        dict(voice="That dust lets blue light pass through more easily near the Sun.", hl={"BLUE"},
             bg="m1", cam=((0.35, 0.38, 0.45), (0.35, 0.38, 0.36)), fx=["glints"]),
        dict(voice="So on the Red Planet, the sunset glows blue.", hl={"BLUE"},
             bg="m1", cam=((0.35, 0.38, 0.45), (0.35, 0.45, 1.0))),
    ])

TURTLE = dict(
    photos={"t1": P("tu1")},
    music=1, particles="bubbles",
    scenes=[
        dict(voice="Sand temperature picks a turtle's sex.", hl={"SAND"},
             bg="t1", cam=((0.45, 0.45, 1.0), (0.45, 0.42, 0.6))),
        dict(voice="For sea turtles, the warmth of the nest decides if babies are male or female.", hl={"WARMTH"},
             bg="t1", cam=((0.45, 0.42, 0.55), (0.45, 0.4, 0.38))),
        dict(voice="Warmer sand makes more females.", hl={"FEMALES"},
             bg="sunset"),
        dict(voice="Cooler sand makes more males.", hl={"MALES"},
             bg="ocean"),
        dict(voice="On some hot beaches in Australia, nearly all young green turtles are female.", hl={"FEMALE"},
             bg="t1", cam=((0.6, 0.6, 0.8), (0.45, 0.42, 0.5))),
        dict(voice="Scientists are watching closely as beaches heat up.", hl={"HEAT"},
             bg="ocean"),
    ])

MANATEE = dict(
    photos={"a2": P("ma2")},
    music=0, particles="bubbles",
    scenes=[
        dict(voice="Manatees are related to elephants.", hl={"ELEPHANTS"},
             bg="a2", cam=((0.55, 0.5, 1.0), (0.6, 0.55, 0.75))),
        dict(voice="They look a bit like walruses, but their closest living relative is the elephant.", hl={"ELEPHANT"},
             bg="a2", cam=((0.6, 0.55, 0.7), (0.62, 0.6, 0.5))),
        dict(voice="Their ancestors walked on land millions of years ago.", hl={"LAND"},
             bg="ocean"),
        dict(voice="Like elephants, manatees grow new teeth that slowly move forward as old ones wear out.", hl={"TEETH"},
             bg="a2", cam=((0.62, 0.62, 0.5), (0.62, 0.62, 0.38))),
        dict(voice="Some even have little nails on their flippers, like an elephant's toenails.", hl={"NAILS"},
             bg="a2", cam=((0.5, 0.75, 0.7), (0.55, 0.6, 0.7))),
        dict(voice="So next time you see a manatee, think of a gentle sea elephant.", hl={"ELEPHANT"},
             bg="a2", cam=((0.6, 0.6, 0.5), (0.55, 0.5, 1.0))),
    ])

CANYON = dict(
    photos={"c1": P("gc1"), "c2": P("gc2")},
    music=2, particles="dust",
    scenes=[
        dict(voice="These rocks are almost two billion years old.", hl={"BILLION"},
             bg="c1", cam=((0.6, 0.5, 1.0), (0.65, 0.55, 0.75))),
        dict(voice="At the very bottom of the Grand Canyon are its oldest rocks.", hl={"OLDEST"},
             bg="c2", cam=((0.5, 0.45, 1.0), (0.55, 0.5, 0.7))),
        dict(voice="The oldest are about one point eight billion years old.", hl={"BILLION"},
             bg="c1", cam=((0.65, 0.5, 0.7), (0.6, 0.45, 0.5))),
        dict(voice="They formed long before dinosaurs, or even the first animals, existed.", hl={"BEFORE"},
             bg="sunset"),
        dict(voice="Over millions of years, the Colorado River carved down to reveal them.", hl={"RIVER"},
             bg="c2", cam=((0.3, 0.45, 0.8), (0.7, 0.45, 0.8))),
        dict(voice="Today the canyon is more than a mile deep in places.", hl={"MILE"},
             bg="c1", cam=((0.6, 0.5, 0.6), (0.55, 0.45, 1.0))),
    ])

SHARK = dict(
    photos={"s1": P("sh1")},
    music=3, particles="bubbles",
    scenes=[
        dict(voice="Sharks are older than trees.", hl={"TREES"},
             bg="s1", cam=((0.75, 0.45, 1.0), (0.82, 0.45, 0.7))),
        dict(voice="Early sharks swam the oceans about four hundred million years ago.", hl={"FOUR"},
             bg="ocean"),
        dict(voice="The first trees didn't appear until about three hundred eighty-five million years ago.", hl={"TREES"},
             bg="sunset"),
        dict(voice="Sharks have survived several mass extinctions, including the one that wiped out the dinosaurs.", hl={"SURVIVED"},
             bg="s1", cam=((0.85, 0.45, 0.6), (0.6, 0.45, 0.8))),
        dict(voice="Their skeletons are made of cartilage instead of bone, light and flexible.", hl={"CARTILAGE"},
             bg="s1", cam=((0.4, 0.35, 0.7), (0.8, 0.45, 0.6))),
        dict(voice="Today there are more than five hundred kinds of sharks.", hl={"FIVE"},
             bg="s1", cam=((0.82, 0.45, 0.5), (0.7, 0.45, 1.0))),
    ])

VIDEOS_ALL = [
    dict(slug="mars_sunset", style="premium", spec=MARS,
         title="Sunsets on Mars Are Blue 🔵 #shorts",
         description="NASA's Curiosity rover caught a blue sunset on the Red Planet! 🚀 Would you watch a sunset on Mars? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #mars",
         sources=["https://www.jpl.nasa.gov/news/nasas-curiosity-rover-views-serene-sundown-on-mars/", "https://svs.gsfc.nasa.gov/11875"]),
    dict(slug="sea_turtles", style="premium", spec=TURTLE,
         title="Sand Decides If a Turtle Is a Boy or Girl 🐢 #shorts",
         description="Warm nests hatch female sea turtles and cool nests hatch males! 🏖️ Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #seaturtle",
         sources=["https://oceanservice.noaa.gov/facts/temperature-dependent.html",
                  "https://www.fisheries.noaa.gov/news/rising-temperatures-turning-major-sea-turtle-population-female"]),
    dict(slug="manatees", style="premium", spec=MANATEE,
         title="Manatees Are Related to Elephants 🐘 #shorts",
         description="The manatee's closest living relative is the elephant! 🌊 What animal relative surprised you most? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #manatee",
         sources=["https://oceantoday.noaa.gov/manateeanatomy/", "https://www.nps.gov/foma/learn/nature/manatee.htm"]),
    dict(slug="grand_canyon", style="premium", spec=CANYON,
         title="These Rocks Are Almost 2 Billion Years Old 🏜️ #shorts",
         description="The Grand Canyon's oldest rocks formed about 1.8 billion years ago, long before dinosaurs! 🪨 Have you been to the Grand Canyon? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #grandcanyon",
         sources=["https://www.nps.gov/articles/000/grcatime-vishnu-basement-rocks.htm", "https://www.nps.gov/articles/000/grcatime-numeric-ages.htm"]),
    dict(slug="sharks", style="premium", spec=SHARK,
         title="Sharks Are Older Than Trees 🦈 #shorts",
         description="Sharks were swimming about 400 million years ago, before the first trees grew! 🌳 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #ocean #sharks",
         sources=["https://www.smithsonianmag.com/smart-news/respect-sharks-are-older-than-trees-3818/",
                  "https://www.livescience.com/animals/sharks/are-sharks-really-older-than-trees"]),
]

VIDEOS = [v for v in VIDEOS_ALL if v["slug"] == "mars_sunset"]
