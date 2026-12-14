"""Day file 2026-12-14-am (morning batch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-14-am/credits.json)."""
import os
DAY = "2026-12-14-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

MISTLETOE = dict(
    photos={"berries": P("mi3"), "tree": P("mi1")},
    music=1, particles="snow",
    scenes=[
        dict(voice="Mistletoe is a parasite.", hl={"PARASITE"},
             bg="berries", cam=((0.45, 0.45, 0.75), (0.5, 0.5, 0.55))),
        dict(voice="It grows on tree branches and steals water from its host.", hl={"STEALS"},
             bg="tree", cam=((0.5, 0.45, 0.8), (0.62, 0.4, 0.5))),
        dict(voice="Rootlike parts burrow through the bark, deep into the tree.", hl={"BURROW"},
             bg="tree", cam=((0.35, 0.5, 0.5), (0.7, 0.35, 0.45))),
        dict(voice="Birds eat its berries, and the seeds are coated in sticky glue.", hl={"STICKY"},
             bg="berries", cam=((0.25, 0.4, 0.55), (0.55, 0.55, 0.45))),
        dict(voice="They stick to a new branch, and another mistletoe begins!", hl={"NEW"},
             bg="tree", cam=((0.6, 0.4, 0.45), (0.5, 0.5, 0.95))),
    ])

MOOSE = dict(
    photos={"head": P("mo2"), "field": P("mo1")},
    music=0, particles="snow",
    scenes=[
        dict(voice="Moose drop their antlers every winter.", hl={"DROP"},
             bg="head", cam=((0.5, 0.35, 0.75), (0.5, 0.4, 0.6))),
        dict(voice="Bulls usually shed them sometime from December to March.", hl={"SHED"},
             bg="head", cam=((0.3, 0.3, 0.5), (0.7, 0.3, 0.5))),
        dict(voice="Then they grow a brand new set, covered in fuzzy velvet.", hl={"NEW", "VELVET"},
             bg="field", cam=((0.6, 0.6, 0.55), (0.6, 0.57, 0.35))),
        dict(voice="Antlers are among the fastest growing tissue of any animal.", hl={"FASTEST"},
             bg="field", cam=((0.6, 0.55, 0.3), (0.55, 0.55, 0.7))),
        dict(voice="A big bull can add about a pound of antler in a single day!", hl={"POUND"},
             bg="head", cam=((0.5, 0.3, 0.45), (0.5, 0.4, 0.9))),
    ])

LIBERTY = dict(
    photos={"close": P("st1"), "night": P("st2"), "harbor": P("st3")},
    music=2, particles="dust",
    scenes=[
        dict(voice="The Statue of Liberty was a lighthouse.", hl={"LIGHTHOUSE"},
             bg="close", cam=((0.38, 0.3, 0.75), (0.3, 0.2, 0.55))),
        dict(voice="In eighteen eighty six, her torch became an official lighthouse.", hl={"TORCH", "OFFICIAL"},
             bg="night", cam=((0.5, 0.35, 0.8), (0.4, 0.25, 0.5))),
        dict(voice="But the light was so weak, ships could barely see it.", hl={"WEAK"},
             bg="night", cam=((0.42, 0.25, 0.5), (0.5, 0.4, 0.75))),
        dict(voice="In nineteen oh two, it was retired as a lighthouse.", hl={"RETIRED"},
             bg="harbor", cam=((0.5, 0.12, 0.5), (0.5, 0.25, 0.75))),
        dict(voice="Today she stands on Liberty Island, cared for by the National Park Service.", hl={"NATIONAL", "PARK"},
             bg="close", cam=((0.3, 0.5, 0.5), (0.4, 0.4, 0.85))),
    ])

URANUS = dict(
    photos={"close": P("ur3"), "voyager": P("ur1"), "earth": P("ur2")},
    music=3, particles="stars",
    scenes=[
        dict(voice="Uranus spins on its side.", hl={"SIDE"},
             bg="earth", cam=((0.64, 0.5, 1.0), (0.62, 0.5, 0.85))),
        dict(voice="Its axis is tipped about ninety eight degrees, so it rolls around the Sun.", hl={"NINETY", "EIGHT", "ROLLS"},
             bg="voyager", cam=((0.5, 0.5, 0.85), (0.5, 0.5, 1.0))),
        dict(voice="This ice giant is about four times wider than Earth.", hl={"FOUR"},
             bg="earth", cam=((0.2, 0.5, 1.0), (0.62, 0.5, 1.0))),
        dict(voice="One trip around the Sun takes eighty four Earth years.", hl={"EIGHTY", "FOUR"},
             bg="close", cam=((0.45, 0.5, 1.0), (0.55, 0.55, 0.8))),
        dict(voice="So each pole gets forty two years of sunlight, then forty two years of darkness!", hl={"SUNLIGHT", "DARKNESS"},
             bg="voyager", cam=((0.5, 0.5, 0.75), (0.5, 0.5, 1.0))),
    ])

VIDEOS = [
    dict(slug="mistletoe", style="premium", spec=MISTLETOE,
         title="Mistletoe Is Secretly a Parasite 🌿 #shorts",
         description="Mistletoe taps into tree branches to steal water, and birds spread its sticky seeds! 🌿 Have you ever stood under mistletoe? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #plants #mistletoe",
         sources=["https://research.fs.usda.gov/treesearch/20128",
                  "https://extension.oregonstate.edu/forests/health-managment/mistletoes-effects-trees-vary-type",
                  "https://www.usgs.gov/news/featured-story/not-just-kissing-mistletoe-and-birds-bees-and-other-beasts-0"]),
    dict(slug="moose", style="premium", spec=MOOSE,
         title="Moose Lose Their Antlers Every Winter 🦌 #shorts",
         description="Bull moose shed their antlers each winter and regrow them, adding up to a pound of bone a day! 🦌 Have you ever found a shed antler? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #moose",
         sources=["https://fws.gov/story/antlers",
                  "https://fws.gov/story/eight-points-about-antlers",
                  "https://www.nationalgeographic.com/animals/article/moose-antlers-horns-shedding-deer"]),
    dict(slug="liberty", style="premium", spec=LIBERTY,
         title="The Statue of Liberty Was a Lighthouse 🗽 #shorts",
         description="From 1886 to 1902, Lady Liberty's torch was an official U.S. lighthouse, but it was too dim to guide ships! 🗽 Have you visited her? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #history #statueofliberty",
         sources=["https://history.uscg.mil/Browse-by-Topic/Assets/Land/All/Article/1991126/statue-of-liberty-light",
                  "https://www.nps.gov/stli/learn/historyculture/places_changing_landscapes.htm",
                  "https://lighthousefriends.com/light.asp?ID=581"]),
    dict(slug="uranus", style="premium", spec=URANUS,
         title="This Planet Spins on Its Side 🪐 #shorts",
         description="Uranus is tipped about 98 degrees, so each pole gets 42 years of sunlight and then 42 years of darkness! 🪐 Which planet is your favorite? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #uranus",
         sources=["https://science.nasa.gov/uranus/facts/",
                  "https://www.mos.org/article/planetary-profile-unusual-uranus",
                  "https://griffithobservatory.lacity.gov/exhibits/gunther-depths-of-space/the-planets/uranus/"]),
]
