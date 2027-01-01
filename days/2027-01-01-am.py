"""Jan 1: lionesses prefer darker manes, 3 Animal Lies #7, goats have rectangular pupils."""
DAY = "2027-01-01-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
LION = dict(
    clips={k: C(k) for k in ("li3", "li7", "li8", "li9", "li10", "li12", "li14")}, music=1, hook_text="Lionesses prefer darker manes.",
    scenes=[
        dict(voice="Lionesses prefer darker manes.", hl={"LIONESSES", "DARKER"}, bg="li7", at=2.0, cam=(0.55, 0.5, 1.0)),
        dict(voice="Scientists tested it with toy lions: one blond, one dark.", hl={"TOY", "BLOND", "DARK"}, bg="li8", at=2.0, cam=(0.42, 0.5, 1.0),
             then=[dict(bg="li12", at=9.3, cam=(0.5, 0.5, 0.95))]),
        dict(voice="Wild females chose the dark one nine times out of ten.", hl={"FEMALES", "NINE", "TEN"}, bg="li14", at=12.0, cam=(0.6, 0.45, 0.9),
             then=[dict(bg="li3", at=12.5, cam=(0.55, 0.5, 1.0))]),
        dict(voice="Why? Dark manes signal testosterone and good food.", hl={"TESTOSTERONE", "FOOD"}, bg="li9", at=6.5, cam=(0.5, 0.5, 1.0)),
        dict(voice="But there's a price: they run hotter in the African sun.", hl={"PRICE", "HOTTER"}, bg="li10", at=0.8, cam=(0.42, 0.5, 1.0),
             then=[dict(bg="li10", at=9.5, cam=(0.68, 0.5, 1.0))]),
    ],
    question="Which would you pick, blond or dark?", question_hl={"BLOND", "DARK"}, question_bg="li9", question_at=11.5, question_cam=(0.5, 0.5, 1.0))
LIES = dict(
    clips={k: C(k) for k in ("pu6", "pu9", "pu10", "pu11", "pu12", "sn1", "sn3", "bb6")}, music=2, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="pu9", at=0.8, cam=(0.5, 0.5, 1.0)),
        dict(voice="Lie one: a dog year is seven human years. A one-year-old dog is already about fifteen.", hl={"DOG", "SEVEN", "FIFTEEN"},
             bg="pu6", at=6.2, cam=(0.69, 0.62, 0.64), then=[dict(bg="pu12", at=11.5, cam=(0.47, 0.5, 1.0)), dict(bg="pu10", at=3.0, cam=(0.57, 0.5, 1.0))]),
        dict(voice="Lie two: snakes are slimy. They're dry, with scales made of the same stuff as your fingernails.", hl={"SNAKES", "DRY", "FINGERNAILS"},
             bg="sn3", at=4.0, cam=(0.55, 0.5, 1.0), then=[dict(bg="sn1", at=0.8, cam=(0.4, 0.5, 1.0))]),
        dict(voice="Lie three: touch a baby bird, and its mother will reject it.", hl={"BABY", "BIRD", "REJECT"}, bg="bb6", at=8.3, cam=(0.5, 0.5, 1.0)),
        dict(voice="Not true. Birds know their chicks by sight and sound, not by your smell.", hl={"SIGHT", "SOUND", "SMELL"}, bg="bb6", at=1.0, cam=(0.55, 0.5, 1.0),
             then=[dict(bg="bb6", at=11.0, cam=(0.5, 0.5, 1.0))]),
    ],
    question="So how old is your dog in human years?", question_hl={"OLD", "DOG"}, question_bg="pu11", question_at=1.0, question_cam=(0.5, 0.5, 1.0))
GOAT = dict(
    clips={k: C(k) for k in ("go2", "go3", "go8", "go9", "go10", "go14", "go22")}, music=3, hook_text="Goats have rectangular pupils.",
    scenes=[
        dict(voice="Goats have rectangular pupils.", hl={"RECTANGULAR", "PUPILS"}, bg="go2", at=0.3, cam=(0.58, 0.35, 0.6)),
        dict(voice="It looks creepy, but it helps keep them alive.", hl={"CREEPY", "ALIVE"}, bg="go9", at=1.4, cam=(0.5, 0.5, 1.0)),
        dict(voice="It works like a wide screen, spotting danger all around.", hl={"WIDE", "SCREEN", "DANGER"}, bg="go8", at=4.0, cam=(0.55, 0.38, 0.5),
             then=[dict(bg="go22", at=4.0, cam=(0.5, 0.35, 0.75))]),
        dict(voice="One problem: goats eat with their heads down.", hl={"PROBLEM", "DOWN"}, bg="go10", at=6.6, cam=(0.42, 0.7, 0.6)),
        dict(voice="So their eyes rotate, 50 degrees or more, to stay level.", hl={"ROTATE", "50", "DEGREES", "LEVEL"}, bg="go3", at=0.3, cam=(0.42, 0.45, 0.75),
             then=[dict(bg="go3", at=3.3, cam=(0.48, 0.5, 0.55))]),
    ],
    question="Would you want goat eyes for a day?", question_hl={"GOAT", "EYES"}, question_bg="go14", question_at=5.5, question_cam=(0.5, 0.45, 0.8))
VIDEOS = [
    dict(slug="lionmane", spec=LION, title="Lionesses Prefer Darker Manes, and Here's Why 🦁 #shorts",
         description="Why do some lions have dark manes?\nIn a Serengeti study with life-sized toy lions, females approached the darker mane about 9 times out of 10. Dark manes are linked to testosterone and good nutrition, but those males also run hotter. 🦁 Which would you pick, blond or dark?" + END,
         hashtags="#shorts #didyouknow #facts #animals #lion", sources=["https://pubmed.ncbi.nlm.nih.gov/12193785/", "https://www.eurekalert.org/news-releases/576077", "https://www.sciencenews.org/?p=34606", "https://lioncenter.umn.edu/our-work/mane-research"]),
    dict(slug="lies7", spec=LIES, title="3 Animal Lies You Still Believe (Dogs, Snakes) 🐶 #shorts",
         description="Is one dog year seven human years? Are snakes slimy? Will a mother bird reject a chick you touched?\nA medium-sized dog's first year is about 15 human years, snakes are dry to the touch, and birds know their chicks by sight and sound (it's still best to leave wild chicks alone). 🐶 So how old is your dog in human years?" + END,
         hashtags="#shorts #didyouknow #facts #animals #dogs", sources=["https://www.akc.org/expert-advice/health/how-to-calculate-dog-years-to-human-years/", "https://mdc.mo.gov/blogs/discover-nature-notes/snake-myths", "https://fpdcc.com/?p=55851", "https://www.allaboutbirds.org/news/if-i-handle-a-baby-bird-will-the-parents-abandon-it/"]),
    dict(slug="goateyes", spec=GOAT, title="Why Goats Have Rectangular Pupils 🐐 #shorts",
         description="Why do goats have rectangular eyes?\nWide, level pupils give grazing animals a panoramic view of the ground, and their eyes rotate by 50 degrees or more to stay level when they eat. 🐐 Would you want goat eyes for a day?" + END,
         hashtags="#shorts #didyouknow #facts #animals #goat", sources=["https://news.berkeley.edu/2015/08/07/pupil-shape-and-ecological-niche/", "https://www.npr.org/sections/health-shots/2015/08/07/430149677/eye-shapes-of-the-animal-world-hint-at-differences-in-our-lifestyles", "https://www.sciencenews.org/article/power-pupils-their-shape"]),
]
