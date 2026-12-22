"""Day file 2026-12-22-pm (af_heart half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-22-pm/credits.json). 4 animals + 1 space myth-buster (Dec 22 = 8/10 animals).
Winter tie-ins: cardinal, Ursid meteor shower (peaks around Dec 22)."""
import os
DAY = "2026-12-22-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

CARDINAL = dict(
    photos={"snow": P("fc2"), "ice": P("fc1"), "male": P("cd1")},
    music=1, particles="snow", hook_text="Female cardinals sing too",
    scenes=[
        dict(voice="You were taught only male birds sing. Female cardinals prove that wrong.", hl={"FEMALE"},
             bg="ice", cam=((0.49, 0.35, 0.82), (0.51, 0.33, 0.7))),
        dict(voice="Few female songbirds in North America sing, but she does, often from her nest.", hl={"NEST"},
             bg="snow", cam=((0.52, 0.55, 1.0), (0.55, 0.52, 0.82))),
        dict(voice="Scientists think she's telling her mate whether to bring food.", hl={"FOOD"},
             bg="male", cam=((0.42, 0.45, 1.0), (0.42, 0.4, 0.8))),
        dict(voice="And cardinals don't migrate, so look for one in the snow this Christmas!", hl={"SNOW", "CHRISTMAS"},
             bg="snow", cam=((0.55, 0.45, 0.75), (0.52, 0.55, 1.0))),
    ])

CHEETAH = dict(
    photos={"walk": P("ch2"), "grass": P("ch1")},
    music=3, particles="dust", hook_text="Cheetahs can't roar. They chirp.",
    scenes=[
        dict(voice="The fastest land animal on Earth can't roar. It chirps like a bird.", hl={"ROAR", "CHIRP"},
             bg="walk", cam=((0.76, 0.5, 0.95), (0.79, 0.47, 0.75))),
        dict(voice="Lions and tigers can roar, but a cheetah's throat isn't built for it.", hl={"THROAT"},
             bg="grass", cam=((0.45, 0.45, 1.0), (0.4, 0.38, 0.75))),
        dict(voice="Females chirp to attract mates, and a loud chirp can carry a whole mile.", hl={"MILE"},
             bg="walk", cam=((0.66, 0.5, 1.0), (0.78, 0.46, 0.8))),
        dict(voice="And when a cheetah relaxes, it purrs, just like a house cat!", hl={"PURRS"},
             bg="grass", cam=((0.4, 0.36, 0.7), (0.5, 0.48, 1.0))),
    ])

METEOR = dict(
    photos={"streak": P("ps3"), "bright": P("mt1"), "trees": P("ps1")},
    music=0, particles="stars", hook_text="Shooting stars aren't stars",
    scenes=[
        dict(voice="You've wished on a shooting star. It was really a tiny bit of space rock.", hl={"STARS", "ROCK"},
             bg="streak", cam=((0.5, 0.2, 0.47), (0.5, 0.2, 0.41))),
        dict(voice="Most of the comet dust in a meteor shower is between a sand grain and a pea in size.", hl={"SAND", "PEA"},
             bg="bright", cam=((0.27, 0.6, 1.0), (0.24, 0.8, 0.8))),
        dict(voice="It hits our air so fast that it burns up in a bright streak.", hl={"BURNS"},
             bg="trees", cam=((0.45, 0.2, 0.7), (0.45, 0.4, 1.0))),
        dict(voice="And every year, the Ursid meteor shower peaks right before Christmas!", hl={"URSID", "CHRISTMAS"},
             bg="streak", cam=((0.45, 0.5, 1.0), (0.5, 0.5, 0.85))),
    ])

ELEPHANT = dict(
    photos={"front": P("el3"), "eat": P("el1"), "side": P("el4")},
    music=2, particles="dust", hook_text="Elephants inhale at 330 mph",
    scenes=[
        dict(voice="An elephant's trunk can suck in air at over three hundred thirty miles per hour.", hl={"330", "THREE", "HUNDRED", "THIRTY"},
             bg="front", cam=((0.52, 0.5, 1.0), (0.54, 0.5, 0.82))),
        dict(voice="Georgia Tech scientists worked that out by studying a zoo elephant.", hl={"SCIENTISTS"},
             bg="eat", cam=((0.54, 0.5, 1.0), (0.54, 0.5, 0.75))),
        dict(voice="With that suction, it can lift a tortilla chip without breaking it.", hl={"TORTILLA", "CHIP"},
             bg="side", cam=((0.6, 0.5, 1.0), (0.68, 0.55, 0.85))),
        dict(voice="And it can slurp almost a gallon of water in one and a half seconds!", hl={"GALLON"},
             bg="front", cam=((0.56, 0.65, 0.75), (0.52, 0.5, 1.0))),
    ])

OPOSSUM = dict(
    photos={"face": P("op2"), "snow": P("op4"), "back": P("op1")},
    music=3, particles="dust", hook_text="Opossums don't choose to play dead",
    scenes=[
        dict(voice="You were taught opossums pretend to be dead. They aren't pretending.", hl={"DEAD", "PRETENDING"},
             bg="face", cam=((0.58, 0.5, 1.0), (0.63, 0.5, 0.8))),
        dict(voice="When one is terrified, its body shuts down on its own. It can't control it.", hl={"CONTROL"},
             bg="snow", cam=((0.38, 0.5, 1.0), (0.32, 0.5, 0.8))),
        dict(voice="It can stay limp for a few minutes, or even for hours.", hl={"HOURS"},
             bg="back", cam=((0.6, 0.5, 1.0), (0.5, 0.5, 0.8))),
        dict(voice="And it's the only marsupial in the US and Canada, with a pouch like a kangaroo's!", hl={"MARSUPIAL", "POUCH"},
             bg="face", cam=((0.62, 0.52, 0.75), (0.55, 0.5, 1.0))),
    ])

END = " Follow for a new fact every day!\n\n" + SPONSOR
VIDEOS = [
    dict(slug="cardinal", style="premium", spec=CARDINAL,
         title="Cardinals Break the Rule: Females Sing Too 🐦 #shorts",
         description="Do female cardinals sing? Yes\nOnly a few female North American songbirds sing, but female northern cardinals do, often from the nest, possibly to tell their mate when to bring food. 🐦 Have you seen a cardinal this winter?" + END,
         hashtags="#shorts #didyouknow #facts #birds #cardinal",
         sources=["https://allaboutbirds.org/guide/Northern_Cardinal/overview",
                  "https://abcbirds.org/bird/northern-cardinal/",
                  "https://www.audubon.org/magazine/10-fun-facts-about-northern-cardinal"]),
    dict(slug="cheetah", style="premium", spec=CHEETAH,
         title="Cheetahs Can't Roar, They Chirp Like Birds 🐆 #shorts",
         description="What sound does a cheetah make?\nCheetahs can't roar: they chirp, purr, growl and hiss, and an intense chirp can be heard a mile away. 🐆 Did you expect a big cat to sound like a bird?" + END,
         hashtags="#shorts #didyouknow #facts #animals #cheetah",
         sources=["https://nationalzoo.si.edu/node/10504",
                  "https://www.fox5atlanta.com/news/cheetah-purrs-for-zookeepers-at-smithsonians-national-zoo"]),
    dict(slug="shootingstar", style="premium", spec=METEOR,
         title="Shooting Stars Aren't Actually Stars 🌠 #shorts",
         description="What are shooting stars made of?\nShooting stars are meteors: bits of comet dust and space rock, mostly between a grain of sand and a pea in size, burning up in our atmosphere. 🌠 Have you ever wished on one?" + END,
         hashtags="#shorts #didyouknow #facts #space #meteor",
         sources=["https://science.nasa.gov/solar-system/meteors-meteorites/facts/",
                  "https://www.nps.gov/articles/000/idkt_shootingstars.htm",
                  "https://astronomia.ign.es/en/ursidas"]),
    dict(slug="elephanttrunk", style="premium", spec=ELEPHANT,
         title="Elephant Trunks Inhale at 330 MPH 🐘 #shorts",
         description="How strong is an elephant's trunk suction?\nGeorgia Tech researchers calculated that elephants inhale at over 330 mph, enough to lift a tortilla chip unbroken or slurp 3.7 liters of water in 1.5 seconds. 🐘 What would you do with a trunk?" + END,
         hashtags="#shorts #didyouknow #facts #animals #elephant",
         sources=["https://qbios.gatech.edu/node/257",
                  "https://www.npr.org/2021/06/02/1002604435/the-secret-to-better-soft-bodied-robots-might-be-found-in-elephant-trunks",
                  "https://royalsociety.org/blog/2021/06/suction-assisted-grabbing-by-elephants/"]),
    dict(slug="opossum", style="premium", spec=OPOSSUM,
         title="Opossums Don't Choose to Play Dead 🐾 #shorts",
         description="Why do opossums play dead?\nPlaying possum is an involuntary reaction to extreme fear: the opossum goes limp for minutes or even hours and can't control it. 🐾 Have you ever seen one do it?" + END,
         hashtags="#shorts #didyouknow #facts #animals #opossum",
         sources=["https://blog.nature.org/2021/05/11/strange-and-surprising-facts-about-opossums",
                  "https://digimorph.geo.utexas.edu/specimens/Didelphis_virginiana/",
                  "https://www.nps.gov/neri/learn/nature/virginia-opossum.htm"]),
]
