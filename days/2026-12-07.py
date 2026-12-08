"""RelateRipples Shorts for 2026-12-07 (premium style). Photos: public domain / CC0 from Wikimedia Commons."""
import os
DAY = "2026-12-07"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

REINDEER = dict(
    photos={"r1": P("reindeer1"), "r2": P("reindeer2"), "r4": P("reindeer4")},
    music=1, particles="snow",
    scenes=[
        dict(voice="Reindeer eyes change color every winter.", hl={"COLOR"},
             bg="r1", cam=((0.5, 0.55, 1.0), (0.47, 0.58, 0.8))),
        dict(voice="In summer, the shiny layer behind their eyes glows golden.", hl={"GOLDEN"},
             bg="r2", cam=((0.6, 0.45, 0.9), (0.72, 0.43, 0.48))),
        dict(voice="But Arctic winters bring weeks of almost total darkness.", hl={"DARKNESS"},
             bg="ice"),
        dict(voice="Pressure builds inside the eye, squeezing tiny fibers closer together.", hl={"SQUEEZING"},
             bg="r2", cam=((0.71, 0.43, 0.55), (0.725, 0.43, 0.38))),
        dict(voice="That turns the layer deep blue, so it catches far more light.", hl={"BLUE"},
             bg="r4", cam=((0.55, 0.5, 1.0), (0.42, 0.55, 0.72))),
        dict(voice="Scientists think winter eyes may be up to a thousand times more sensitive.", hl={"THOUSAND"},
             bg="r1", cam=((0.47, 0.6, 0.62), (0.46, 0.6, 0.42))),
    ])

METEORS = dict(
    photos={"m1": P("meteor1"), "m2": P("meteor2"), "sky": P("sky")},
    music=2, particles="stars",
    scenes=[
        dict(voice="Geminid meteors come from an asteroid.", hl={"ASTEROID"},
             bg="m1", cam=((0.5, 0.5, 1.0), (0.57, 0.5, 0.8)), fx=["glints"]),
        dict(voice="Most meteor showers are dusty leftovers from comets.", hl={"COMETS"},
             bg="m2", cam=((0.35, 0.5, 0.9), (0.6, 0.55, 0.62)), fx=["glints"]),
        dict(voice="But the Geminids come from a rocky asteroid called Phaethon.", hl={"PHAETHON"},
             bg="space"),
        dict(voice="Phaethon swings around the Sun every one point four years, shedding rocky debris.", hl={"SUN"},
             bg="space"),
        dict(voice="Every December, Earth plows through that trail, and it lights up our sky.", hl={"DECEMBER"},
             bg="sky", cam=((0.35, 0.4, 0.9), (0.62, 0.38, 0.75)), fx=["glints"]),
        dict(voice="Under dark skies, the peak can bring over a hundred meteors an hour.", hl={"HUNDRED"},
             bg="m1", cam=((0.57, 0.5, 0.75), (0.5, 0.5, 0.95)), fx=["glints"]),
    ])

POINSETTIA = dict(
    photos={"p1": P("poin1"), "p2": P("poin2")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Poinsettia petals aren't petals at all.", hl={"PETALS"},
             bg="p2", cam=((0.5, 0.5, 1.0), (0.5, 0.48, 0.85))),
        dict(voice="Those big red shapes are actually special leaves called bracts.", hl={"LEAVES", "BRACTS"},
             bg="p1", cam=((0.5, 0.35, 0.95), (0.5, 0.28, 0.6))),
        dict(voice="The real flowers are the tiny yellow buds right in the center.", hl={"YELLOW"},
             bg="p2", cam=((0.5, 0.48, 0.7), (0.5, 0.47, 0.38))),
        dict(voice="The bracts only turn red after weeks of long, dark nights.", hl={"DARK"},
             bg="p1", cam=((0.45, 0.3, 0.6), (0.55, 0.35, 0.85))),
        dict(voice="That's why poinsettias burst into color right around the holidays.", hl={"HOLIDAYS"},
             bg="p1", cam=((0.5, 0.5, 1.0), (0.5, 0.42, 0.9))),
        dict(voice="In Mexico, wild poinsettias grow into shrubs taller than ten feet.", hl={"MEXICO"},
             bg="p2", cam=((0.5, 0.47, 0.5), (0.5, 0.5, 1.0))),
    ])

VIDEOS = [
    dict(slug="reindeer_eyes", style="premium", spec=REINDEER,
         title="Reindeer Eyes Turn Blue in Winter 🦌 #shorts",
         description="Reindeer eyes shift from gold to deep blue to see through the Arctic winter. 👀 Which animal has the coolest eyes? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #reindeer",
         sources=["https://pubmed.ncbi.nlm.nih.gov/24174115/",
                  "https://www.ucl.ac.uk/news/2022/jul/opinion-how-reindeer-eyes-transform-winter-give-them-twilight-vision",
                  "https://www.nationalgeographic.com/science/article/why-are-reindeer-eyes-golden-in-summer-but-blue-in-winter"]),
    dict(slug="geminids", style="premium", spec=METEORS,
         title="This Meteor Shower Comes From an Asteroid ☄️ #shorts",
         description="The Geminids peak in mid-December, and they come from asteroid 3200 Phaethon, not a comet. 🌠 Have you ever seen a shooting star? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #geminids",
         sources=["https://science.nasa.gov/solar-system/meteors-meteorites/geminids/",
                  "https://science.nasa.gov/geminids/"]),
    dict(slug="poinsettia", style="premium", spec=POINSETTIA,
         title="Poinsettia Petals Aren't Petals 🌺 #shorts",
         description="The red 'petals' are bracts, special leaves. The real flowers are the tiny yellow buds in the middle! 🎄 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #plants #christmas",
         sources=["https://hgic.clemson.edu/factsheet/poinsettia/",
                  "https://extension.illinois.edu/houseplants/poinsettia",
                  "https://plants.ces.ncsu.edu/plants/euphorbia-pulcherrima/"]),
]
