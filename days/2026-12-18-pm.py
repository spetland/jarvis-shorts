"""Day file 2026-12-18-pm (af_heart half of the 8:00-9:00 AM launch). Premium style (calm final template),
real public-domain/CC0 photos (see photos/2026-12-18-pm/credits.json)."""
import os
DAY = "2026-12-18-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "\nPresented by Northbound Sites: https://northboundsites.netlify.app"

PISA = dict(
    photos={"tower": P("pi1"), "piazza": P("pi2")},
    music=3, particles="dust", hook_text="Pisa leaned before it was finished",
    scenes=[
        dict(voice="The Leaning Tower of Pisa started leaning before it was finished.", hl={"LEANING"},
             bg="tower", cam=((0.5, 0.45, 0.8), (0.5, 0.4, 0.62))),
        dict(voice="By the third floor, the soft ground below was already sinking.", hl={"SOFT", "GROUND"},
             bg="tower", cam=((0.5, 0.78, 0.55), (0.5, 0.74, 0.42))),
        dict(voice="Then wars paused building for about a century, letting the soil settle.", hl={"CENTURY"},
             bg="piazza", cam=((0.86, 0.45, 1.0), (0.93, 0.42, 0.8))),
        dict(voice="Around 2000, engineers removed soil beneath it. Now it leans safely!", hl={"SAFELY"},
             bg="tower", cam=((0.5, 0.32, 0.62), (0.5, 0.22, 0.45))),
    ])

CAUSEWAY = dict(
    photos={"shore": P("gc1"), "steps": P("gc2")},
    music=2, particles="dust", hook_text="Lava built 40,000 stone columns",
    scenes=[
        dict(voice="You'd swear people built this. Lava made forty thousand columns.", hl={"LAVA", "THOUSAND"},
             bg="shore", cam=((0.5, 0.65, 0.8), (0.52, 0.7, 0.6))),
        dict(voice="Sixty million years ago, thick lava here cooled slowly and evenly.", hl={"SLOWLY"},
             bg="steps", cam=((0.5, 0.7, 0.6), (0.45, 0.72, 0.45))),
        dict(voice="As it shrank, it cracked into mostly six-sided columns.", hl={"SIX-SIDED"},
             bg="shore", cam=((0.6, 0.8, 0.5), (0.7, 0.84, 0.36))),
        dict(voice="This is Northern Ireland's Giant's Causeway, with columns nearly 40 feet tall!", hl={"CAUSEWAY"},
             bg="shore", cam=((0.3, 0.5, 1.0), (0.6, 0.5, 1.0))),
    ])

MOON = dict(
    photos={"far": P("mo1"), "edge": P("mo4"), "earth": P("mo2"), "luna3": P("mo3")},
    music=1, particles="stars", hook_text="The Moon's dark side isn't dark",
    scenes=[
        dict(voice="The dark side of the Moon isn't dark at all.", hl={"DARK"},
             bg="far", cam=((0.5, 0.5, 0.8), (0.5, 0.5, 0.64))),
        dict(voice="It's just the far side, hidden because the Moon spins once every orbit.", hl={"FAR", "SIDE"},
             bg="edge", cam=((0.5, 0.6, 1.0), (0.55, 0.58, 0.8))),
        dict(voice="Here it is fully lit by the Sun, crossing in front of Earth.", hl={"LIT"},
             bg="earth", cam=((0.45, 0.6, 0.9), (0.4, 0.62, 0.62))),
        dict(voice="No one saw it until 1959, when a Soviet probe snapped this blurry photo!", hl={"1959"},
             bg="luna3", cam=((0.5, 0.5, 1.0), (0.48, 0.5, 0.78))),
    ])

CROW = dict(
    photos={"close": P("cr3"), "ice": P("cr1"), "fly": P("cr2")},
    music=0, particles="dust", hook_text="Crows never forget your face",
    scenes=[
        dict(voice="You can't fool a crow. It remembers your face and warns the whole flock.", hl={"FACE"},
             bg="close", cam=((0.48, 0.45, 1.0), (0.46, 0.4, 0.75))),
        dict(voice="Scientists trapped crows while wearing one scary mask, then let them go.", hl={"MASK"},
             bg="ice", cam=((0.7, 0.5, 0.8), (0.73, 0.45, 0.55))),
        dict(voice="For years after, crows scolded and mobbed anyone wearing that mask.", hl={"YEARS"},
             bg="fly", cam=((0.5, 0.55, 0.8), (0.52, 0.55, 0.55))),
        dict(voice="Even crows that were never caught joined in. They learned it from the others!", hl={"LEARNED"},
             bg="close", cam=((0.5, 0.5, 1.0), (0.45, 0.5, 0.8))),
    ])

SEAHORSE = dict(
    photos={"sh": P("sh1")},
    music=3, particles="bubbles", hook_text="Seahorse dads give birth",
    scenes=[
        dict(voice="A seahorse dad can give birth to a thousand babies at once.", hl={"DAD", "THOUSAND"},
             bg="sh", cam=((0.45, 0.42, 1.0), (0.42, 0.36, 0.86))),
        dict(voice="The female puts her eggs into a pouch on the male's belly.", hl={"POUCH"},
             bg="sh", cam=((0.55, 0.5, 0.9), (0.56, 0.55, 0.72))),
        dict(voice="He carries them for two to four weeks, supplying oxygen and nutrients.", hl={"WEEKS"},
             bg="sh", cam=((0.5, 0.62, 1.0), (0.5, 0.52, 0.86))),
        dict(voice="Then he pushes them out as tiny, fully formed seahorses, ready to swim!", hl={"SWIM"},
             bg="sh", cam=((0.42, 0.4, 0.86), (0.45, 0.5, 1.0))),
    ])

VIDEOS = [
    dict(slug="pisa", style="premium", spec=PISA,
         title="Pisa's Tower Started Leaning in 1178 🏰 #shorts",
         description="Why the Leaning Tower of Pisa leans\nSoft ground had started sinking by the third floor, so it leaned before it was done. 🇮🇹 Would you climb it? Follow for a new fact every day!" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #pisa #history",
         sources=["https://www.history.com/articles/why-does-the-leaning-tower-of-pisa-lean",
                  "https://www.pbs.org/wgbh/nova/pisa/panorighttowe.html"]),
    dict(slug="causeway", style="premium", spec=CAUSEWAY,
         title="Lava Made the Giant's Causeway's 40,000 Columns 🌋 #shorts",
         description="How the Giant's Causeway columns formed\nA lava flow cooled slowly 60 million years ago and cracked into mostly six-sided columns. 🌊 Which natural wonder should we cover next? Follow for a new fact every day!" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #geology #northernireland",
         sources=["https://www.bgs.ac.uk/discovering-geology/maps-and-resources/office-geology/the-giants-causeway-and-causeway-coast/",
                  "https://www.nationaltrust.org.uk/visit/northern-ireland/giants-causeway/history-of-giants-causeway"]),
    dict(slug="moon", style="premium", spec=MOON,
         title="Nobody Saw the Moon's Far Side Until 1959 🌕 #shorts",
         description="Why the dark side of the Moon isn't dark\nThe far side gets as much sunlight as the near side; we never see it because the Moon is tidally locked. 🔭 Did you think it was always dark? Follow for a new fact every day!" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #space #moon",
         sources=["https://starchild.gsfc.nasa.gov/docs/StarChild/solar_system_level2/dark_side.html",
                  "https://www.pbs.org/newshour/science/never-see-far-side-moon"]),
    dict(slug="crow", style="premium", spec=CROW,
         title="Crows Remember Your Face for Years 🐦 #shorts",
         description="Crows recognize and remember human faces\nUniversity of Washington crows mobbed a 'dangerous' mask for years, and crows that were never caught learned it too. 🐦 Have crows ever followed you? Follow for a new fact every day!" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #crows",
         sources=["https://www.washington.edu/news/2012/09/10/crows-react-to-threats-in-human-like-way/",
                  "https://www.allaboutbirds.org/news/?p=177",
                  "https://nwf.org/Magazines/National-Wildlife/2013/DecJan/Animals/Crows-Recognizing-Faces"]),
    dict(slug="seahorse", style="premium", spec=SEAHORSE,
         title="Seahorse Dads Give Birth to 1,000 Babies 🐴 #shorts",
         description="Male seahorses get pregnant and give birth\nThe female leaves her eggs in the male's pouch, and he carries them for weeks. 🌊 What other animal dads deserve credit? Follow for a new fact every day!" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #seahorse",
         sources=["https://oceanservice.noaa.gov/facts/seahorse.html",
                  "https://www.nationalgeographic.com/pages/article/seahorse-fathers-take-reins-in-childbirth"]),
]
