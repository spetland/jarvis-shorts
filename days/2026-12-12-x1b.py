"""Extra batch for 2026-12-12 (x1, Adam voice)."""
import os
DAY = "2026-12-12-x1"  # photos dir
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

HUMMINGBIRD = dict(
    photos={"h1": P("hb1"), "h2": P("hb2")},
    music=1, particles="dust",
    scenes=[
        dict(voice="Hummingbirds can fly backwards.", hl={"BACKWARDS"},
             bg="h1", cam=((0.5, 0.5, 1.0), (0.55, 0.42, 0.75))),
        dict(voice="They're the only birds that can truly hover and fly in reverse.", hl={"REVERSE"},
             bg="h2", cam=((0.3, 0.35, 0.8), (0.22, 0.3, 0.45))),
        dict(voice="Their wings sweep in a figure eight instead of just flapping up and down.", hl={"EIGHT"},
             bg="h1", cam=((0.6, 0.5, 0.6), (0.65, 0.4, 0.45))),
        dict(voice="That pushes air on the forward stroke and the back stroke.", hl={"BOTH", "BACK"},
             bg="h1", cam=((0.5, 0.6, 0.8), (0.55, 0.45, 0.6))),
        dict(voice="So they can hover, sip nectar, then back right out of a flower.", hl={"NECTAR"},
             bg="h2", cam=((0.25, 0.3, 0.5), (0.4, 0.4, 0.95))),
        dict(voice="Other birds can only drift backwards when the wind pushes them.", hl={"WIND"},
             bg="h1", cam=((0.55, 0.42, 0.5), (0.5, 0.5, 1.0))),
    ])

OWL = dict(
    photos={"o1": P("ow1"), "o2": P("ow2")},
    music=2, particles="dust",
    scenes=[
        dict(voice="Owls can't move their eyes.", hl={"EYES"},
             bg="o1", cam=((0.5, 0.55, 1.0), (0.5, 0.52, 0.55))),
        dict(voice="Their eyes are shaped like tubes and locked in place inside the skull.", hl={"TUBES", "LOCKED"},
             bg="o1", cam=((0.5, 0.52, 0.5), (0.5, 0.52, 0.36))),
        dict(voice="So instead, an owl turns its whole head, up to two hundred seventy degrees.", hl={"HEAD"},
             bg="o2", cam=((0.45, 0.45, 1.0), (0.45, 0.4, 0.7))),
        dict(voice="Scientists at Johns Hopkins wondered how that doesn't cut off blood to the brain.", hl={"BLOOD"},
             bg="o1", cam=((0.5, 0.75, 0.8), (0.5, 0.6, 0.6))),
        dict(voice="They found extra wide openings in the neck bones that protect the arteries.", hl={"ARTERIES"},
             bg="o1", cam=((0.45, 0.6, 0.6), (0.55, 0.55, 0.6))),
        dict(voice="Owl blood vessels can even swell to store extra blood while they turn.", hl={"SWELL"},
             bg="o1", cam=((0.5, 0.52, 0.45), (0.5, 0.55, 1.0))),
    ])

BISON = dict(
    photos={"b1": P("bi1")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Bison run thirty-five miles an hour.", hl={"MILES"},
             bg="b1", cam=((0.72, 0.5, 1.0), (0.8, 0.52, 0.8))),
        dict(voice="They're the largest land mammal in North America.", hl={"LARGEST"},
             bg="b1", cam=((0.62, 0.5, 0.95), (0.75, 0.5, 0.8))),
        dict(voice="Big males can weigh up to two thousand pounds.", hl={"THOUSAND"},
             bg="b1", cam=((0.45, 0.5, 0.7), (0.55, 0.45, 0.55))),
        dict(voice="Even so, they can easily outrun a person.", hl={"OUTRUN"},
             bg="b1", cam=((0.8, 0.55, 0.5), (0.85, 0.55, 0.38))),
        dict(voice="That's why Yellowstone tells visitors to stay at least twenty-five yards away.", hl={"YARDS"},
             bg="sunset"),
        dict(voice="Bison are also the national mammal of the United States.", hl={"NATIONAL"},
             bg="b1", cam=((0.85, 0.55, 0.45), (0.75, 0.5, 1.0))),
    ])

GEYSERS = dict(
    photos={"g2": P("of2")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Half the world's geysers are here.", hl={"HALF"},
             bg="g2", cam=((0.5, 0.5, 1.0), (0.52, 0.42, 0.75))),
        dict(voice="Yellowstone National Park holds more than half of all the geysers on Earth.", hl={"HALF"},
             bg="g2", cam=((0.3, 0.6, 0.8), (0.7, 0.55, 0.8))),
        dict(voice="Its most famous one is Old Faithful.", hl={"FAITHFUL"},
             bg="g2", cam=((0.52, 0.45, 0.6), (0.52, 0.35, 0.45))),
        dict(voice="It erupts about every hundred minutes, day and night.", hl={"HUNDRED"},
             bg="g2", cam=((0.52, 0.3, 0.45), (0.52, 0.5, 0.7))),
        dict(voice="Rangers can predict its eruptions, so crowds gather right on time.", hl={"PREDICT"},
             bg="sunset"),
        dict(voice="The heat comes from a giant volcano under the park.", hl={"VOLCANO"},
             bg="g2", cam=((0.5, 0.7, 0.6), (0.5, 0.5, 1.0))),
    ])

JUPITER = dict(
    photos={"j1": P("ju1")},
    music=2, particles="stars",
    scenes=[
        dict(voice="This storm is bigger than Earth.", hl={"EARTH"},
             bg="j1", cam=((0.3, 0.35, 1.0), (0.26, 0.28, 0.7))),
        dict(voice="Jupiter's Great Red Spot is a giant storm, wider than our whole planet.", hl={"WIDER"},
             bg="j1", cam=((0.26, 0.28, 0.6), (0.26, 0.28, 0.42))),
        dict(voice="It has been raging since at least the eighteen hundreds.", hl={"RAGING"},
             bg="space"),
        dict(voice="Long ago, it was big enough to swallow three Earths.", hl={"THREE"},
             bg="j1", cam=((0.2, 0.4, 0.9), (0.5, 0.5, 0.9))),
        dict(voice="But it has been shrinking, and scientists still don't know exactly why.", hl={"SHRINKING"},
             bg="space"),
        dict(voice="Strangely, as the storm gets smaller, it's growing taller.", hl={"TALLER"},
             bg="j1", cam=((0.26, 0.28, 0.45), (0.4, 0.4, 1.0))),
    ])

VIDEOS_ALL = [
    dict(slug="hummingbirds", style="premium", spec=HUMMINGBIRD,
         title="Hummingbirds Can Fly Backwards 🐦 #shorts",
         description="Hummingbirds are the only birds that can truly hover and fly in reverse! 🌺 Have you seen one at your feeder? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #birds #hummingbird",
         sources=["https://nationalzoo.si.edu/migratory-birds/hummingbirds", "https://gardens.si.edu/?p=80719"]),
    dict(slug="owls", style="premium", spec=OWL,
         title="Owls Can't Move Their Eyes 🦉 #shorts",
         description="Owls turn their heads up to 270 degrees because their eyes are locked in place! 👀 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #owl",
         sources=["https://www.nationalgeographic.com/animals/article/how-owls-twist-heads-almost-360-degrees",
                  "https://www.livescience.com/26771-how-owls-rotate-heads.html"]),
    dict(slug="bison", style="premium", spec=BISON,
         title="Bison Can Run 35 Miles an Hour 🦬 #shorts",
         description="North America's biggest land mammal can weigh 2,000 pounds and still outrun you! 🏃 Have you seen a bison in person? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #bison",
         sources=["https://www.nps.gov/articles/15-facts-about-bison.htm", "https://www.nps.gov/mnrr/learn/nature/bison.htm"]),
    dict(slug="geysers", style="premium", spec=GEYSERS,
         title="Half the World's Geysers Are Here 🌋 #shorts",
         description="Yellowstone has more than half of all the geysers on Earth, including Old Faithful! 💨 Would you visit? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #nature #yellowstone",
         sources=["https://www.nps.gov/yell/planyourvisit/exploreoldfaithful.htm", "https://www.nps.gov/yell/learn/nature/geyseractivity.htm"]),
    dict(slug="jupiter", style="premium", spec=JUPITER,
         title="This Storm Is Bigger Than Earth 🌪️ #shorts",
         description="Jupiter's Great Red Spot has raged for centuries and is still wider than Earth! 🪐 Which planet should we cover next? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #jupiter",
         sources=["https://www.jpl.nasa.gov/news/jupiters-great-red-spot-is-smaller-than-ever-measured",
                  "https://science.nasa.gov/missions/juno/jupiters-great-red-spot-getting-taller-as-it-shrinks/"]),
]

VIDEOS = [v for v in VIDEOS_ALL if v["slug"] in ("bison", "geysers")]
