"""Day file 2026-12-21-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-21-am/credits.json). Follow-ups of winners: "Black Bears Can Skip the Bathroom for 6 Months"
(Dec 19, bear colors) and "Seahorse Dads Give Birth to 1,000 Babies" (Dec 18, seahorse swimming).
Holiday tie-in (Dec 20 weekly review): holly berries."""
import os
DAY = "2026-12-21-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

BEAR = dict(
    photos={"pair": P("bk1"), "meadow": P("bk2"), "woods": P("bk3")},
    music=0, particles="dust", hook_text="Black bears aren't always black",
    scenes=[
        dict(voice="You were taught black bears are black. Lots of them are brown.", hl={"BROWN"},
             bg="pair", cam=((0.42, 0.5, 0.75), (0.45, 0.5, 0.6))),
        dict(voice="They can be brown, cinnamon, blond, blue-gray, or even white.", hl={"CINNAMON", "BLOND"},
             bg="meadow", cam=((0.4, 0.45, 0.8), (0.47, 0.42, 0.55))),
        dict(voice="In the dry West, many black bears are brown or cinnamon colored.", hl={"WEST"},
             bg="woods", cam=((0.62, 0.5, 0.7), (0.7, 0.5, 0.5))),
        dict(voice="Scientists traced that cinnamon color to a single gene mutation!", hl={"GENE"},
             bg="pair", cam=((0.4, 0.5, 1.0), (0.45, 0.5, 0.85))),
    ])

STAR = dict(
    photos={"milky": P("st1"), "blue": P("st3"), "dark": P("st2")},
    music=2, particles="stars", hook_text="Stars don't actually twinkle",
    scenes=[
        dict(voice="Every twinkling star you've ever seen was actually shining perfectly steady.", hl={"STEADY"},
             bg="milky", cam=((0.6, 0.4, 0.7), (0.58, 0.35, 0.55)), fx=["glints"]),
        dict(voice="Its light gets bent back and forth by moving pockets of our air.", hl={"AIR"},
             bg="blue", cam=((0.4, 0.25, 0.55), (0.6, 0.25, 0.55)), fx=["glints"]),
        dict(voice="Planets twinkle much less, because their light comes from a tiny disk, not a point.", hl={"PLANETS"},
             bg="dark", cam=((0.5, 0.5, 1.0), (0.5, 0.45, 0.75)), fx=["glints"]),
        dict(voice="In space, stars don't twinkle at all. That's one reason Hubble orbits up there!", hl={"HUBBLE"},
             bg="milky", cam=((0.4, 0.35, 0.8), (0.5, 0.3, 0.6)), fx=["glints"]),
    ])

PORC = dict(
    photos={"face": P("pc2"), "tree": P("pc3"), "branch": P("pc4")},
    music=1, particles="dust", hook_text="Porcupines can't shoot their quills",
    scenes=[
        dict(voice="A porcupine has 30,000 quills, but it can't shoot a single one.", hl={"30,000"},
             bg="face", cam=((0.5, 0.5, 0.8), (0.5, 0.52, 0.6))),
        dict(voice="Instead, the quills pop loose when a predator touches them.", hl={"TOUCHES"},
             bg="tree", cam=((0.35, 0.45, 0.95), (0.4, 0.45, 0.8))),
        dict(voice="A threatened porcupine will also smack attackers with its spiky tail.", hl={"TAIL"},
             bg="branch", cam=((0.62, 0.5, 1.0), (0.6, 0.5, 0.8))),
        dict(voice="Each quill has hundreds of tiny barbs, so it's really hard to pull out!", hl={"BARBS"},
             bg="face", cam=((0.5, 0.3, 0.7), (0.5, 0.25, 0.5))),
    ])

HOLLY = dict(
    photos={"bunch": P("ho4"), "sky": P("ho1"), "flowers": P("ho3"), "branch": P("ho2")},
    music=3, particles="snow", hook_text="Only female holly grows red berries",
    scenes=[
        dict(voice="You'd think every holly gets berries. Only the female plants do.", hl={"FEMALE"},
             bg="bunch", cam=((0.45, 0.4, 0.8), (0.45, 0.42, 0.6))),
        dict(voice="Most hollies are either male or female, and look alike until they bloom.", hl={"MALE", "FEMALE"},
             bg="sky", cam=((0.4, 0.4, 0.8), (0.5, 0.45, 0.65))),
        dict(voice="In spring, bees carry pollen from male flowers over to the females.", hl={"BEES"},
             bg="flowers", cam=((0.3, 0.45, 0.7), (0.4, 0.45, 0.5))),
        dict(voice="No male holly nearby? Then the female stays green, with no Christmas berries!", hl={"CHRISTMAS"},
             bg="flowers", cam=((0.65, 0.3, 0.6), (0.6, 0.25, 0.45))),
    ])

SEA = dict(
    photos={"fin": P("sh4"), "curl": P("sh3")},
    music=2, particles="bubbles", hook_text="Seahorses are terrible swimmers",
    scenes=[
        dict(voice="Seahorses beat their back fin up to 35 times a second, and still barely move.", hl={"35"},
             bg="fin", cam=((0.5, 0.4, 0.85), (0.5, 0.42, 0.7))),
        dict(voice="They have no tail fin, so that tiny fin on their back does almost all the work.", hl={"BACK"},
             bg="fin", cam=((0.6, 0.5, 0.7), (0.62, 0.52, 0.5))),
        dict(voice="They swim so weakly that strong currents can sweep them away.", hl={"CURRENTS"},
             bg="ocean", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.8))),
        dict(voice="So they wrap their curly tails around seagrass and hold on tight!", hl={"SEAGRASS"},
             bg="curl", cam=((0.5, 0.7, 0.8), (0.5, 0.75, 0.6))),
    ])

VIDEOS = [
    dict(slug="bearcolors", style="premium", spec=BEAR,
         title="Black Bears Come in 6 Different Colors 🐻 #shorts",
         description="Why black bears aren't always black\nBlack bears can be black, brown, cinnamon, blond, blue-gray or white; in the dry West many are brown or cinnamon. 🐻 What color bear have you seen in the wild? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #blackbear",
         sources=["https://nps.gov/bica/learn/nature/black-bears.htm",
                  "https://bear.org/?p=72",
                  "https://www.usgs.gov/publications/genetic-architecture-and-evolution-color-variation-american-black-bears",
                  "https://nwf.org/Educational-Resources/Wildlife-Guide/Mammals/Black-Bear"]),
    dict(slug="twinkle", style="premium", spec=STAR,
         title="Stars Don't Actually Twinkle ✨ #shorts",
         description="Why do stars twinkle? It's our atmosphere\nMoving pockets of air bend starlight; planets twinkle less because they appear as tiny disks, and above the atmosphere stars don't twinkle at all. ✨ When did you last see a really dark, starry sky? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #space #stars",
         sources=["https://webarchive.library.unt.edu/eot2008/20080916155746/http:/imagine.gsfc.nasa.gov/docs/ask_astro/answers/981217a.html",
                  "https://earthsky.org/astronomy-essentials/why-dont-planets-twinkle-as-stars-do/",
                  "https://www.hko.gov.hk/en/education/earth-science/optical-phenomena/00356-why-do-stars-twinkle.html"]),
    dict(slug="porcupine", style="premium", spec=PORC,
         title="Porcupines Have 30,000 Quills but Can't Shoot One 🦔 #shorts",
         description="Can porcupines shoot their quills? No\nA porcupine's ~30,000 quills detach on contact, it swats attackers with its tail, and each quill has hundreds of tiny barbs. 🦔 What animal myth did you believe as a kid? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #porcupine",
         sources=["https://www.smithsonianmag.com/blogs/national-zoo-conservation-biology-institute/2026/10/06/11-fascinating-facts-about-north-american-porcupines/",
                  "https://massaudubon.org/news/latest/the-truth-about-porcupine-projectiles",
                  "https://www.nps.gov/articles/000/fast-facts-porcupines.htm",
                  "https://magazine.outdoornebraska.gov/?p=147462"]),
    dict(slug="holly", style="premium", spec=HOLLY,
         title="Only Female Holly Grows Red Berries 🎄 #shorts",
         description="Why some holly bushes never get berries\nMost hollies are male or female; only females make berries, and only if bees bring pollen from a male nearby. 🎄 Do you decorate with holly at Christmas? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #plants #holly",
         sources=["https://extension.psu.edu/why-doesnt-my-holly-have-berries",
                  "https://nwdistrict.ifas.ufl.edu/hort/2020/12/04/not-all-holly-plants-produce-berries-for-christmas/",
                  "https://extension.illinois.edu/blogs/good-growing/2021-12-23-add-some-color-your-winter-landscape-growing-holly",
                  "https://libanswers.nybg.org/faq/222861"]),
    dict(slug="seahorseswim", style="premium", spec=SEA,
         title="Seahorses Beat Their Fin 35 Times a Second 🌊 #shorts",
         description="Why seahorses are such slow swimmers\nSeahorses have no tail fin; a tiny back fin flutters up to 35 times a second, currents can sweep them away, so they grip seagrass with their tails. 🌊 Have you ever seen a seahorse in real life? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #seahorse",
         sources=["https://projectseahorse.org/seahorses-have-fast-fluttering-fins-funfactfriday/",
                  "https://www.ifaw.org/animals/seahorses",
                  "https://ebsco.com/research-starters/zoology/seahorses",
                  "https://www.nationalgeographic.com/animals/fish/facts/seahorses"]),
]
