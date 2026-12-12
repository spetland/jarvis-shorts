"""Extra noon batch for 2026-12-12 (part C). Voice: af_heart (current voice)."""
import os
DAY = "2026-12-12-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

MONARCH = dict(
    photos={"m1": P("mn1")},
    music=2, particles="dust",
    scenes=[
        dict(voice="These butterflies fly three thousand miles.", hl={"THOUSAND"},
             bg="m1", cam=((0.45, 0.5, 1.0), (0.42, 0.55, 0.75))),
        dict(voice="Each fall, monarchs travel from the U.S. and Canada all the way to Mexico.", hl={"MEXICO"},
             bg="sunset"),
        dict(voice="The ones that make the trip are a special super generation.", hl={"SUPER"},
             bg="m1", cam=((0.42, 0.6, 0.7), (0.4, 0.45, 0.5))),
        dict(voice="They live about eight times longer than regular monarchs.", hl={"EIGHT"},
             bg="m1", cam=((0.35, 0.35, 0.55), (0.45, 0.65, 0.6))),
        dict(voice="They spend the winter packed together in the mountain forests of Mexico.", hl={"WINTER"},
             bg="sunset"),
        dict(voice="In spring, it takes several generations to make the trip back north.", hl={"GENERATIONS"},
             bg="m1", cam=((0.42, 0.55, 0.5), (0.45, 0.5, 1.0))),
    ])

MAUNA = dict(
    photos={"k1": P("mk1")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Everest isn't Earth's tallest mountain.", hl={"EVEREST"},
             bg="k1", cam=((0.5, 0.45, 1.0), (0.55, 0.45, 0.8))),
        dict(voice="Everest is the highest above sea level, at about twenty-nine thousand feet.", hl={"HIGHEST"},
             bg="sunset"),
        dict(voice="But Hawaii's Mauna Kea starts deep down on the ocean floor.", hl={"FLOOR"},
             bg="ocean"),
        dict(voice="Measured from its base, it's nearly thirty-three thousand five hundred feet tall.", hl={"TALL"},
             bg="k1", cam=((0.3, 0.6, 0.8), (0.6, 0.35, 0.8))),
        dict(voice="More than half of the mountain is hidden underwater.", hl={"UNDERWATER"},
             bg="ocean"),
        dict(voice="So from base to peak, it's thousands of feet taller than Everest.", hl={"TALLER"},
             bg="k1", cam=((0.55, 0.5, 0.55), (0.5, 0.45, 1.0))),
    ])

VIDEOS = [
    dict(slug="monarchs", style="premium", spec=MONARCH,
         title="These Butterflies Fly 3,000 Miles 🦋 #shorts",
         description="A super generation of monarchs flies up to 3,000 miles to Mexico every fall! 🌎 Have you seen a monarch this year? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #butterfly",
         sources=["https://www.fws.gov/story/phenomenal-monarch-migration",
                  "https://www.worldwildlife.org/resources/explainers/the-great-monarch-migration/"]),
    dict(slug="mauna_kea", style="premium", spec=MAUNA,
         title="Everest Isn't the Tallest Mountain 🏔️ #shorts",
         description="Measured from its base on the ocean floor, Hawaii's Mauna Kea is about 33,500 feet tall! 🌋 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #mountains",
         sources=["https://www.usgs.gov/faqs/how-big-are-hawaiian-volcanoes",
                  "https://www.guinnessworldrecords.com/world-records/tallest-mountain.html"]),
]
