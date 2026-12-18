"""Day file 2026-12-18-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-18-am/credits.json)."""
import os
DAY = "2026-12-18-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

FOX = dict(
    photos={"stand": P("fx2"), "hunt": P("fx1"), "pounce": P("fx3")},
    music=2, particles="snow", hook_text="Foxes hear mice under snow",
    scenes=[
        dict(voice="You'd never hear it, but foxes hear mice under 3 feet of snow.", hl={"3", "SNOW"},
             bg="stand", cam=((0.4, 0.5, 0.8), (0.36, 0.45, 0.62)), fx=["glints"]),
        dict(voice="Their big ears swivel to pinpoint tiny squeaks from up to 100 feet away.", hl={"100", "FEET"},
             bg="stand", cam=((0.36, 0.45, 0.6), (0.33, 0.38, 0.42))),
        dict(voice="Then the fox leaps high and dives nose-first into the snow.", hl={"DIVES"},
             bg="pounce", cam=((0.72, 0.6, 0.75), (0.74, 0.64, 0.5))),
        dict(voice="It breaks through right on top of the mouse and pins it down!", hl={"PINS"},
             bg="hunt", cam=((0.4, 0.55, 0.7), (0.37, 0.57, 0.42)), fx=["glints"]),
    ])

MARS = dict(
    photos={"disk": P("ma1"), "land": P("ma3")},
    music=1, particles="stars", hook_text="Mars is covered in rust",
    scenes=[
        dict(voice="You've seen the Red Planet your whole life. That red is actually rust.", hl={"RUST"},
             bg="disk", cam=((0.5, 0.5, 0.75), (0.5, 0.5, 0.6))),
        dict(voice="Iron in Martian rocks reacted with water and oxygen long ago.", hl={"IRON"},
             bg="land", cam=((0.3, 0.45, 1.0), (0.7, 0.45, 1.0))),
        dict(voice="Over billions of years, that rust crumbled into fine red dust.", hl={"DUST"},
             bg="land", cam=((0.5, 0.55, 0.8), (0.5, 0.65, 0.55))),
        dict(voice="Wind spreads it everywhere, and dust storms can wrap nearly the whole planet!", hl={"WHOLE", "PLANET"},
             bg="disk", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.7))),
    ])

WOMBAT = dict(
    photos={"face": P("wb2"), "cubes": P("wb4"), "pile": P("wb3"), "fence": P("wb1")},
    music=0, particles="dust", hook_text="Wombats poop perfect cubes",
    scenes=[
        dict(voice="You thought all poop was round. Wombats make theirs into cubes.", hl={"CUBES"},
             bg="face", cam=((0.5, 0.62, 0.7), (0.5, 0.62, 0.5))),
        dict(voice="They're the only known animals whose droppings come out shaped like little blocks.", hl={"BLOCKS"},
             bg="cubes", cam=((0.5, 0.5, 0.8), (0.5, 0.5, 0.55))),
        dict(voice="Scientists found the wombat's gut walls stretch unevenly, squeezing out corners.", hl={"CORNERS"},
             bg="pile", cam=((0.48, 0.55, 0.6), (0.48, 0.55, 0.38))),
        dict(voice="Flat sides stop the cubes rolling away, which may help wombats mark territory!", hl={"TERRITORY"},
             bg="fence", cam=((0.6, 0.55, 0.9), (0.62, 0.55, 0.6))),
    ])

COFFEE = dict(
    photos={"cherries": P("cf1"), "plant": P("cf2")},
    music=3, particles="dust", hook_text="Coffee beans aren't beans",
    scenes=[
        dict(voice="Every cup of coffee you've ever had started as a bright red cherry.", hl={"CHERRY"},
             bg="cherries", cam=((0.55, 0.3, 0.75), (0.55, 0.3, 0.55))),
        dict(voice="Coffee beans aren't beans at all. They're the seeds of that fruit.", hl={"SEEDS"},
             bg="cherries", cam=((0.6, 0.6, 0.7), (0.68, 0.82, 0.4))),
        dict(voice="Most coffee cherries hold two seeds, pressed flat against each other.", hl={"TWO"},
             bg="cherries", cam=((0.68, 0.82, 0.45), (0.8, 0.82, 0.35))),
        dict(voice="The cherries grow green on the plant, then turn red as they ripen!", hl={"RED"},
             bg="plant", cam=((0.45, 0.35, 0.8), (0.45, 0.3, 0.55))),
    ])

BLOOD = dict(
    photos={"falls": P("bf2"), "aerial": P("bf3"), "top": P("bf1")},
    music=2, particles="snow", hook_text="Antarctica's waterfall runs blood red",
    scenes=[
        dict(voice="In 1911, explorers thought algae turned this Antarctic waterfall red. They were wrong.", hl={"WRONG"},
             bg="falls", cam=((0.62, 0.45, 0.6), (0.62, 0.5, 0.45)), fx=["glints"]),
        dict(voice="The red comes from salty, iron-rich water trapped deep beneath the glacier.", hl={"IRON"},
             bg="aerial", cam=((0.65, 0.5, 0.9), (0.7, 0.45, 0.6))),
        dict(voice="When that brine leaks out and meets the air, the iron turns red.", hl={"RED"},
             bg="top", cam=((0.5, 0.4, 0.8), (0.55, 0.42, 0.5))),
        dict(voice="So Blood Falls keeps staining the white ice a deep red!", hl={"BLOOD", "FALLS"},
             bg="falls", cam=((0.5, 0.5, 1.0), (0.6, 0.5, 0.75)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="fox", style="premium", spec=FOX,
         title="Foxes Can Hear Mice Under 3 Feet of Snow 🦊 #shorts",
         description="How red foxes hunt mice under the snow\nA fox can pinpoint squeaks from 100 feet away, then dive nose-first to pin its prey. 🦊 Have you ever seen a fox pounce? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #fox",
         sources=["https://www.nps.gov/articles/species-spotlight-red-fox.htm",
                  "https://www.nps.gov/articles/fox.htm"]),
    dict(slug="mars", style="premium", spec=MARS,
         title="Mars Is Red Because It's Covered in Rust 🔴 #shorts",
         description="Why Mars is red\nIron in Martian rocks rusted long ago and the wind spread the red dust across the planet. 🚀 Would you visit Mars? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #mars",
         sources=["https://www.nasa.gov/solar-system/nasa-new-study-on-why-mars-is-red-supports-potentially-habitable-past/",
                  "https://www.esa.int/ESA_Multimedia/Images/2025/02/Why_is_Mars_red",
                  "https://science.nasa.gov/solar-system/scientists-track-perfect-storm-on-mars"]),
    dict(slug="wombat", style="premium", spec=WOMBAT,
         title="Why Wombat Poop Comes Out Square 🟫 #shorts",
         description="Why wombats poop cubes\nUneven gut walls shape wombat droppings into cubes that don't roll away. 🐾 What's the weirdest animal fact you know? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #wombat",
         sources=["https://www.smithsonianmag.com/smart-news/scientists-have-solved-mystery-how-wombats-poop-cubes-180976898/",
                  "https://www.pbs.org/wgbh/nova/article/wombats-poop-cubes",
                  "https://www.nationalgeographic.com/animals/article/wombat-poop-cube-why-is-it-square-shaped"]),
    dict(slug="coffee", style="premium", spec=COFFEE,
         title="Coffee Beans Are Actually Cherry Seeds ☕ #shorts",
         description="Coffee beans are seeds from the coffee cherry\nEach coffee cherry usually holds two seeds, the beans we roast. ☕ How do you take your coffee? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #coffee #food",
         sources=["https://sca.coffee/research/botany",
                  "https://clacs.ku.edu/coffee-plant"]),
    dict(slug="bloodfalls", style="premium", spec=BLOOD,
         title="Antarctica Has a Blood-Red Waterfall 🧊 #shorts",
         description="Why Blood Falls in Antarctica is red\nIron-rich brine from under Taylor Glacier turns red when it meets the air. ❄️ Would you visit Antarctica? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #antarctica #geology",
         sources=["https://hub.jhu.edu/2023/06/26/blood-falls-mystery/",
                  "https://www.nationalgeographic.com/science/article/blood-falls-antarctica-explained",
                  "https://earthsky.org/earth/what-makes-blood-falls-red-antarctica/"]),
]
