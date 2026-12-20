"""Day file 2026-12-20-pm (af_heart half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-20-pm/credits.json). 4 animals + 1 space myth-buster; Earth/geography and food skipped (loser rule)."""
import os
DAY = "2026-12-20-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

ISS = dict(
    photos={"iss": P("is4"), "limb": P("is1"), "night": P("is3")},
    music=3, particles="stars", hook_text="Space station gravity is still 90%",
    scenes=[
        dict(voice="You were taught there's no gravity in space. It's wrong.", hl={"WRONG"},
             bg="iss", cam=((0.5, 0.5, 0.75), (0.5, 0.5, 0.55))),
        dict(voice="Up at the space station, Earth's gravity is still about 90 percent as strong.", hl={"90"},
             bg="limb", cam=((0.4, 0.5, 0.8), (0.42, 0.5, 0.6)), fx=["glints"]),
        dict(voice="Astronauts float because the station is constantly falling around the Earth.", hl={"FALLING"},
             bg="night", cam=((0.35, 0.5, 1.0), (0.6, 0.5, 1.0)), fx=["glints"]),
        dict(voice="It flies sideways so fast that it keeps missing the ground!", hl={"MISSING"},
             bg="iss", cam=((0.5, 0.5, 1.0), (0.5, 0.48, 0.7))),
    ])

OSTRICH = dict(
    photos={"head": P("os1"), "neck": P("os2"), "full": P("os3")},
    music=0, particles="dust", hook_text="Ostriches never bury their heads",
    scenes=[
        dict(voice="You were taught ostriches bury their heads in sand. It's a myth.", hl={"MYTH"},
             bg="neck", cam=((0.42, 0.35, 0.8), (0.4, 0.3, 0.6))),
        dict(voice="An ostrich with its head buried in sand wouldn't even be able to breathe.", hl={"BREATHE"},
             bg="head", cam=((0.42, 0.45, 1.0), (0.4, 0.42, 0.8))),
        dict(voice="Instead, they dig shallow holes in the ground to lay their eggs.", hl={"EGGS"},
             bg="full", cam=((0.5, 0.6, 1.0), (0.5, 0.55, 0.75))),
        dict(voice="When they lean down to turn those eggs, their heads seem to disappear!", hl={"DISAPPEAR"},
             bg="neck", cam=((0.4, 0.5, 1.0), (0.42, 0.35, 0.75))),
    ])

FOX = dict(
    photos={"white": P("af1"), "brown": P("af2")},
    music=2, particles="snow", hook_text="Arctic foxes survive minus 58 degrees",
    scenes=[
        dict(voice="Arctic foxes can survive temperatures of minus 58 degrees Fahrenheit.", hl={"58"},
             bg="white", cam=((0.4, 0.35, 0.7), (0.4, 0.35, 0.5)), fx=["glints"]),
        dict(voice="In winter, their thick, fluffy coat turns snow white to match the ice.", hl={"WHITE"},
             bg="white", cam=((0.4, 0.45, 1.0), (0.4, 0.5, 0.75)), fx=["glints"]),
        dict(voice="In summer, they shed it for a thinner coat of brown and gray.", hl={"BROWN"},
             bg="brown", cam=((0.45, 0.5, 0.9), (0.5, 0.45, 0.65))),
        dict(voice="Even their paws grow thick fur in winter, like snow boots!", hl={"PAWS"},
             bg="white", cam=((0.4, 0.6, 1.0), (0.4, 0.68, 0.8)), fx=["glints"]),
    ])

LEOPARD = dict(
    photos={"snow": P("sl1"), "walk": P("sl2"), "snarl": P("sl3")},
    music=0, particles="snow", hook_text="Snow leopards can't roar",
    scenes=[
        dict(voice="You'd think a snow leopard roars like a lion. It can't.", hl={"CAN'T"},
             bg="snow", cam=((0.42, 0.55, 0.7), (0.42, 0.52, 0.5)), fx=["glints"]),
        dict(voice="Its throat is built more like a smaller cat's, without the parts needed to roar.", hl={"THROAT"},
             bg="walk", cam=((0.4, 0.45, 0.9), (0.38, 0.4, 0.65))),
        dict(voice="Instead, snow leopards hiss, growl, moan and yowl.", hl={"HISS", "GROWL"},
             bg="snarl", cam=((0.38, 0.55, 0.85), (0.35, 0.58, 0.6))),
        dict(voice="And to say hello, they make a friendly puffing sound called a chuff!", hl={"CHUFF"},
             bg="snow", cam=((0.5, 0.5, 1.0), (0.42, 0.55, 0.7)), fx=["glints"]),
    ])

CHAM = dict(
    photos={"veiled": P("ch4"), "fern": P("ch3"), "curl": P("ch1")},
    music=2, particles="dust", hook_text="Chameleons change color to talk",
    scenes=[
        dict(voice="You were taught chameleons change color to hide. That's mostly wrong.", hl={"WRONG"},
             bg="veiled", cam=((0.4, 0.45, 0.7), (0.35, 0.42, 0.5))),
        dict(voice="Their biggest color changes are actually signals to other chameleons.", hl={"SIGNALS"},
             bg="fern", cam=((0.5, 0.55, 0.85), (0.5, 0.5, 0.6))),
        dict(voice="Males flash brighter colors to show off to rivals and mates.", hl={"BRIGHTER"},
             bg="veiled", cam=((0.5, 0.5, 1.0), (0.45, 0.5, 0.75))),
        dict(voice="They also turn darker to soak up heat, and lighter to cool down!", hl={"HEAT"},
             bg="curl", cam=((0.5, 0.5, 1.0), (0.45, 0.55, 0.85))),
    ])

VIDEOS = [
    dict(slug="issgravity", style="premium", spec=ISS,
         title="Astronauts Still Feel 90% of Earth's Gravity 🚀 #shorts",
         description="Is there gravity on the International Space Station?\nYes: at the station's height, Earth's gravity is still about 90% as strong. Astronauts float because they are in constant free fall around Earth. 🚀 Would you want to float in space? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #space #mythbusting",
         sources=["https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-microgravity-grades-5-8/",
                  "https://www.snexplores.org/article/explainer-gravity-and-microgravity"]),
    dict(slug="ostrichsand", style="premium", spec=OSTRICH,
         title="Ostriches Never Bury Their Heads in Sand 🐦 #shorts",
         description="Do ostriches really bury their heads in the sand? No\nOstriches dig shallow nests in the ground and lower their heads to turn their eggs, which makes it look like their heads are buried. 🐦 Which animal myth surprised you most? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #ostrich",
         sources=["https://kids.nationalgeographic.com/nature/article/animal-myths-busted",
                  "https://www.mcgill.ca/oss/article/did-you-know/ostriches-their-heads-sand",
                  "https://livescience.com/animals/birds/do-ostriches-really-bury-their-heads-in-the-sand"]),
    dict(slug="arcticfox", style="premium", spec=FOX,
         title="Arctic Foxes Survive -58°F in Winter 🦊 #shorts",
         description="How arctic foxes survive the cold\nArctic foxes handle temperatures near -58°F (-50°C), turn white in winter, brown in summer, and grow fur on their feet. 🦊 What's the coldest weather you've been out in? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #arcticfox",
         sources=["https://www.nps.gov/kova/learn/nature/arctic-fox.htm",
                  "https://www.adfg.alaska.gov/static/education/wns/arctic_fox.pdf",
                  "https://www.ifaw.org/animals/arctic-foxes"]),
    dict(slug="snowleopard", style="premium", spec=LEOPARD,
         title="Snow Leopards Can't Roar 🐆 #shorts",
         description="Why snow leopards can't roar\nSnow leopards lack the specialized larynx that lions and tigers use to roar. They hiss, growl, moan, yowl and make a friendly chuff instead. 🐆 Which big cat is your favorite? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #snowleopard",
         sources=["https://animals.sandiegozoo.org/node/146",
                  "https://www.philadelphiazoo.org/animals/snow-leopard/",
                  "https://snowleopard.org/snow-leopard-facts/behavior/"]),
    dict(slug="chameleon", style="premium", spec=CHAM,
         title="Chameleons Change Color to Talk, Not Hide 🦎 #shorts",
         description="Why chameleons really change color\nResearch shows chameleons' most dramatic color changes are social signals to rivals and mates, and they also darken or lighten to control body heat. 🦎 Did you think it was camouflage? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #chameleon",
         sources=["https://www.nationalgeographic.com/animals/article/chameleon-camouflage-color-change-myth-news",
                  "https://pmc.ncbi.nlm.nih.gov/articles/PMC2214816",
                  "https://www.sciencefocus.com/nature/how-do-chameleons-change-colour/"]),
]
