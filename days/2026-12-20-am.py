"""Day file 2026-12-20-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-20-am/credits.json). Follow-ups of Dec 17 winners: "Venus Flytraps Can Actually Count" (flytrap)
and "Beavers Have Iron in Their Teeth" (beaver dam)."""
import os
DAY = "2026-12-20-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

DAM = dict(
    photos={"beaver": P("bv2"), "dam": P("bd3"), "pond": P("bd1")},
    music=0, particles="dust", hook_text="Beavers built a dam visible from space",
    scenes=[
        dict(voice="Beavers built a dam so big you can see it from space.", hl={"SPACE"},
             bg="beaver", cam=((0.55, 0.55, 0.85), (0.58, 0.58, 0.65))),
        dict(voice="It's in Canada's Wood Buffalo National Park, about half a mile long.", hl={"HALF", "MILE"},
             bg="dam", cam=((0.3, 0.6, 1.0), (0.7, 0.6, 1.0))),
        dict(voice="Nobody knew it existed until a scientist spotted it on satellite images in 2007.", hl={"2007"},
             bg="pond", cam=((0.35, 0.6, 1.0), (0.42, 0.62, 0.75))),
        dict(voice="Generations of beavers likely built it, and almost nobody visits!", hl={"GENERATIONS"},
             bg="beaver", cam=((0.5, 0.5, 1.0), (0.45, 0.55, 0.75))),
    ])

GOLD = dict(
    photos={"orange": P("gf1"), "white": P("gf2"), "pond": P("gf3")},
    music=2, particles="bubbles", hook_text="Goldfish memory isn't 3 seconds",
    scenes=[
        dict(voice="You were told goldfish have a 3 second memory. It's wrong.", hl={"3", "WRONG"},
             bg="orange", cam=((0.6, 0.45, 0.75), (0.62, 0.45, 0.55)), fx=["glints"]),
        dict(voice="In one study, goldfish learned to push a little lever whenever they wanted food.", hl={"LEVER"},
             bg="white", cam=((0.45, 0.6, 0.8), (0.45, 0.62, 0.6))),
        dict(voice="Three months later, they still remembered exactly how to do the trick.", hl={"MONTHS"},
             bg="pond", cam=((0.3, 0.5, 1.0), (0.6, 0.5, 1.0)), fx=["glints"]),
        dict(voice="Scientists say fish memories can last weeks, months, even years!", hl={"YEARS"},
             bg="orange", cam=((0.55, 0.5, 1.0), (0.6, 0.45, 0.75))),
    ])

TRAP = dict(
    photos={"trap": P("vf2"), "bed": P("vf3")},
    music=1, particles="dust", hook_text="Flytraps aren't from the jungle",
    scenes=[
        dict(voice="You'd think flytraps come from a jungle. They come from North Carolina.", hl={"JUNGLE"},
             bg="trap", cam=((0.5, 0.45, 0.8), (0.52, 0.42, 0.6))),
        dict(voice="Wild ones only grow within about 75 miles of Wilmington.", hl={"75"},
             bg="bed", cam=((0.5, 0.6, 1.0), (0.55, 0.62, 0.8))),
        dict(voice="Their boggy soil is so poor in nutrients that they catch bugs to survive.", hl={"BUGS"},
             bg="trap", cam=((0.56, 0.3, 0.6), (0.58, 0.28, 0.45))),
        dict(voice="And they need wildfires to clear away taller plants that block their sunlight!", hl={"WILDFIRES"},
             bg="bed", cam=((0.5, 0.5, 0.8), (0.45, 0.55, 1.0))),
    ])

BULL = dict(
    photos={"front": P("bu3"), "field": P("bu1"), "long": P("bu2")},
    music=3, particles="dust", hook_text="Red doesn't make bulls angry",
    scenes=[
        dict(voice="You were taught red makes bulls angry. It's a myth.", hl={"MYTH"},
             bg="front", cam=((0.55, 0.35, 0.75), (0.55, 0.33, 0.55))),
        dict(voice="Bulls are red-green colorblind, so a red cape doesn't stand out to them.", hl={"COLORBLIND"},
             bg="field", cam=((0.45, 0.5, 1.0), (0.5, 0.45, 0.8))),
        dict(voice="In tests, bulls ignored red flags that stayed still, but charged at moving ones.", hl={"MOVING"},
             bg="long", cam=((0.35, 0.5, 1.0), (0.6, 0.55, 1.0))),
        dict(voice="It's the movement that sets them off. The red is just tradition!", hl={"MOVEMENT"},
             bg="front", cam=((0.55, 0.4, 1.0), (0.55, 0.35, 0.75))),
    ])

BAT = dict(
    photos={"rock": P("bt4"), "face": P("bt5"), "cave": P("bt7")},
    music=1, particles="stars", hook_text="Bats aren't blind at all",
    scenes=[
        dict(voice="You were taught bats are blind. In fact, bats can actually see.", hl={"SEE"},
             bg="rock", cam=((0.42, 0.42, 0.75), (0.42, 0.42, 0.55))),
        dict(voice="Their small eyes are very sensitive, made for seeing in dim light.", hl={"SENSITIVE"},
             bg="face", cam=((0.42, 0.32, 0.8), (0.42, 0.3, 0.6))),
        dict(voice="They can still see in conditions that we would call pitch black.", hl={"PITCH", "BLACK"},
             bg="cave", cam=((0.42, 0.45, 1.0), (0.42, 0.45, 0.8))),
        dict(voice="Many bats also use echolocation, but their eyes still help them get around!", hl={"ECHOLOCATION"},
             bg="rock", cam=((0.42, 0.45, 1.0), (0.42, 0.42, 0.75))),
    ])

VIDEOS = [
    dict(slug="beaverdam", style="premium", spec=DAM,
         title="Beavers Built a Dam You Can See From Space 🦫 #shorts",
         description="The world's largest beaver dam can be seen from space\nIn Canada's Wood Buffalo National Park, a beaver dam about half a mile long was only discovered on satellite images in 2007. 🦫 What's the biggest thing you've seen an animal build? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #beaver",
         sources=["https://pc.gc.ca/pn-np/nt/woodbuffalo/nature/beaver_gallery",
                  "https://www.guinnessworldrecords.com/world-records/longest-beaver-dam",
                  "https://www.ctvnews.ca/mobile/canadian-beavers-build-world-s-largest-dam-1.510070",
                  "https://phys.org/news/2010-05-world-biggest-beaver-northern-canada.html"]),
    dict(slug="goldfish", style="premium", spec=GOLD,
         title="Goldfish Don't Have a 3-Second Memory 🐠 #shorts",
         description="Goldfish memory is not 3 seconds\nIn a University of Plymouth study, goldfish learned to push a lever for food and still remembered it months later. 🐠 Do you think your pet remembers you? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #goldfish",
         sources=["https://livescience.com/goldfish-memory.html",
                  "https://www.discoverwildlife.com/fish/goldfish-memory",
                  "https://www.discovermagazine.com/planet-earth/goldfish-may-have-longer-memories-than-just-three-seconds"]),
    dict(slug="flytraprange", style="premium", spec=TRAP,
         title="Wild Venus Flytraps Live Near Just 1 City 🪴 #shorts",
         description="Where Venus flytraps grow in the wild\nWild Venus flytraps grow only in the Carolinas, within about 75 miles of Wilmington, NC, in nutrient-poor bogs kept open by fire. 🪴 Have you ever owned a flytrap? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #plants #venusflytrap",
         sources=["https://www.ncpedia.org/venus-flytrap",
                  "https://www.fws.gov/species/venus-flytrap-dionaea-muscipula",
                  "https://www.scientificamerican.com/article/how-does-the-venus-flytra/",
                  "https://sierraclub.org/sierra/captivating-venus-flytrap"]),
    dict(slug="bullsred", style="premium", spec=BULL,
         title="Red Doesn't Make Bulls Angry 🐂 #shorts",
         description="Do bulls really hate the color red?\nBulls are red-green colorblind; tests showed they charge at movement, not at the color red. 🐂 What animal myth did you grow up believing? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #mythbusting",
         sources=["https://www.livescience.com/33700-bulls-charge-red.html",
                  "https://www.wtamu.edu/~cbaird/sq/2012/12/12/what-is-it-about-red-that-makes-bulls-so-angry/"]),
    dict(slug="batsblind", style="premium", spec=BAT,
         title="Bats Aren't Actually Blind 🦇 #shorts",
         description="Are bats blind? No\nBats have small but very sensitive eyes that work in dim light, and many species also echolocate. 🦇 Have you ever seen a bat up close? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #bats",
         sources=["https://www.usgs.gov/faqs/are-bats-blind",
                  "https://www.usgs.gov/programs/species-management-research-program/science/species-we-study-bats"]),
]
