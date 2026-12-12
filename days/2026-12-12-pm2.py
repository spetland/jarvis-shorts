"""Extra noon batch for 2026-12-12 (part B). Voice: am_adam."""
import os
DAY = "2026-12-12-pm"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

SATURN = dict(
    photos={"s1": P("sat1"), "s2": P("sat2")},
    music=3, particles="stars",
    scenes=[
        dict(voice="Saturn could float in water.", hl={"FLOAT"},
             bg="s1", cam=((0.5, 0.45, 1.0), (0.5, 0.45, 0.8)), fx=["glints"]),
        dict(voice="It's about nine times wider than our entire planet.", hl={"NINE"},
             bg="s2", cam=((0.6, 0.6, 1.0), (0.8, 0.82, 0.55))),
        dict(voice="But Saturn is mostly hydrogen and helium, the lightest gases there are.", hl={"HYDROGEN", "HELIUM"},
             bg="s2", cam=((0.35, 0.45, 0.8), (0.4, 0.4, 0.55))),
        dict(voice="That makes it the only planet less dense than water.", hl={"WATER"},
             bg="space"),
        dict(voice="So in a big enough bathtub, Saturn would actually float.", hl={"BATHTUB"},
             bg="s1", cam=((0.45, 0.45, 0.6), (0.55, 0.45, 0.95)), fx=["glints"]),
        dict(voice="Of course, a bathtub that big could never exist.", hl={"NEVER"},
             bg="space"),
    ])

MOON = dict(
    photos={"m2": P("mo2")},
    music=0, particles="stars",
    scenes=[
        dict(voice="The Moon is slowly leaving us.", hl={"LEAVING"},
             bg="m2", cam=((0.45, 0.45, 1.0), (0.38, 0.3, 0.6)), fx=["glints"]),
        dict(voice="Every year, it drifts about one and a half inches farther away.", hl={"INCHES"},
             bg="space"),
        dict(voice="That's about as fast as your fingernails grow.", hl={"FINGERNAILS"},
             bg="m2", cam=((0.38, 0.27, 0.45), (0.38, 0.27, 0.36))),
        dict(voice="We know because Apollo astronauts left mirrors on the Moon.", hl={"MIRRORS"},
             bg="space"),
        dict(voice="Scientists bounce lasers off them to measure the distance.", hl={"LASERS"},
             bg="m2", cam=((0.6, 0.6, 0.9), (0.45, 0.4, 0.8)), fx=["glints"]),
        dict(voice="The measurements are accurate down to just a few millimeters.", hl={"MILLIMETERS"},
             bg="m2", cam=((0.38, 0.3, 0.6), (0.4, 0.4, 1.0))),
    ])

OTTER = dict(
    photos={"o3": P("ot3")},
    music=1, particles="bubbles",
    scenes=[
        dict(voice="No animal has thicker fur.", hl={"THICKER"},
             bg="o3", cam=((0.55, 0.5, 1.0), (0.56, 0.42, 0.7)), fx=["glints"]),
        dict(voice="Sea otters pack up to a million hairs into every square inch.", hl={"MILLION"},
             bg="o3", cam=((0.56, 0.4, 0.6), (0.56, 0.35, 0.4))),
        dict(voice="Unlike seals and whales, they have no blubber to keep warm.", hl={"BLUBBER"},
             bg="ocean"),
        dict(voice="Instead, tiny bubbles of air get trapped in that thick fur.", hl={"AIR"},
             bg="o3", cam=((0.4, 0.6, 0.8), (0.6, 0.55, 0.75)), fx=["glints"]),
        dict(voice="That layer of air keeps their skin dry in icy water.", hl={"DRY"},
             bg="ocean"),
        dict(voice="That's why sea otters spend hours every day grooming their coat.", hl={"GROOMING"},
             bg="o3", cam=((0.56, 0.45, 0.5), (0.55, 0.5, 1.0)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="saturn", style="premium", spec=SATURN,
         title="Saturn Could Float in Water 🪐 #shorts",
         description="Saturn is the only planet less dense than water, so in a giant bathtub it would float! 🛁 Which planet is your favorite? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #saturn",
         sources=["https://science.nasa.gov/saturn/facts/"]),
    dict(slug="moon", style="premium", spec=MOON,
         title="The Moon Is Slowly Leaving Us 🌕 #shorts",
         description="The Moon drifts about 1.5 inches farther from Earth every year, about as fast as your fingernails grow! 🌙 Did you know this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #moon",
         sources=["https://www.nasa.gov/missions/laser-beams-reflected-between-earth-and-moon-boost-science/",
                  "https://www.jpl.nasa.gov/news/apollo-11-experiment-continues-to-return-valuable-data/"]),
    dict(slug="sea_otter", style="premium", spec=OTTER,
         title="No Animal Has Thicker Fur Than This 🦦 #shorts",
         description="Sea otters have up to a million hairs per square inch and no blubber at all! 🌊 What's your favorite ocean animal? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #seaotter",
         sources=["https://www.nps.gov/chis/learn/nature/sea-otter.htm",
                  "https://www.guinnessworldrecords.com/world-records/77983-densest-fur"]),
]
