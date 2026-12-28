"""Dec 28: horses can't mouth-breathe, 3 Animal Lies #3, puma = cougar = mountain lion."""
DAY = "2026-12-28-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
HORSE = dict(
    clips={k: C(k) for k in ("ho6", "hn1", "hn2", "hn3", "gb5", "ga5", "ho4")}, music=2, hook_text="Horses can't breathe through their mouths.",
    scenes=[
        dict(voice="Horses can't breathe through their mouths.", hl={"MOUTHS"}, bg="ho6", at=5.0, cam=(0.52, 0.5, 1.0)),
        dict(voice="And it gets stranger when they run.", hl={"STRANGER"}, bg="ga5", at=2.2, cam=(0.46, 0.5, 1.0)),
        dict(voice="A long, soft palate seals the mouth off from the windpipe.", hl={"SEALS", "PALATE"}, bg="hn1", at=1.0, cam=(0.36, 0.5, 1.0)),
        dict(voice="So every breath goes through the nose.", hl={"NOSE"}, bg="hn2", at=8.4, cam=(0.31, 0.5, 1.0)),
        dict(voice="And at a gallop, breathing locks to their legs: one stride, one breath, every time.", hl={"ONE", "STRIDE", "BREATH"},
             bg="gb5", at=2.6, cam=(0.45, 0.5, 1.0), then=[dict(bg="ga5", at=5.6, cam=(0.46, 0.5, 1.0))]),
    ],
    question="Could you run a mile with your mouth shut?", question_hl={"MOUTH", "SHUT"}, question_bg="ho4", question_at=5.0, question_cam=(0.5, 0.5, 1.0))
LIES = dict(
    clips={k: C(k) for k in ("wo1", "wo3", "wo6", "pe3", "pe4", "pe5", "ra1", "ra3", "ra5")}, music=1, sponsor_pos="right", hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="wo1", at=0.3, cam=(0.37, 0.5, 1.0)),
        dict(voice="Lie one: wolves fight to become the alpha. Most wild packs are just a family, led by mom and dad.", hl={"FAMILY", "MOM", "DAD"},
             bg="wo3", at=2.5, cam=(0.22, 0.5, 1.0), then=[dict(bg="wo6", at=0.5, cam=(0.56, 0.5, 1.0))]),
        dict(voice="Lie two: penguins need snow. These ones live on African beaches, and another kind lives right at the equator.", hl={"AFRICAN", "BEACHES", "EQUATOR"},
             bg="pe5", at=0.4, cam=(0.52, 0.5, 1.0), then=[dict(bg="pe3", at=5.6, cam=(0.38, 0.5, 1.0)), dict(bg="pe4", at=3.0, cam=(0.45, 0.5, 1.0))]),
        dict(voice="Lie three: rabbits live on carrots. For them, a carrot is basically candy.", hl={"CARROTS", "CANDY"},
             bg="ra1", at=0.3, cam=(0.47, 0.5, 1.0), then=[dict(bg="ra1", at=4.0, cam=(0.45, 0.62, 0.75))]),
        dict(voice="What should fill their bowl? Mostly hay and grass.", hl={"HAY", "GRASS"}, bg="ra5", at=2.0, cam=(0.27, 0.5, 1.0)),
    ],
    question="Which one did you learn from a cartoon?", question_hl={"CARTOON"}, question_bg="pe5", question_at=3.4, question_cam=(0.52, 0.5, 1.0))
PUMA = dict(
    clips={k: C(k) for k in ("pu1", "pu2", "pu4")}, music=3, sponsor_pos="left", hook_text="Pumas, cougars, mountain lions: same cat.",
    scenes=[
        dict(voice="Pumas, cougars, mountain lions: same cat.", hl={"SAME", "CAT"}, bg="pu1", at=0.3, cam=(0.53, 0.5, 1.0)),
        dict(voice="And that's not even close to the full list.", hl={"LIST"}, bg="pu4", at=1.0, cam=(0.52, 0.55, 0.9)),
        dict(voice="It roams from Canada to southern Chile, so everyone named it.", hl={"CANADA", "CHILE"},
             bg="pu2", at=3.0, cam=(0.42, 0.42, 0.8)),
        dict(voice="Catamount? Florida panther? Still this cat.", hl={"CATAMOUNT", "PANTHER"}, bg="pu4", at=6.0, cam=(0.57, 0.65, 0.75)),
        dict(voice="With over forty names in English alone, it holds the world record for mammals.", hl={"FORTY", "RECORD"},
             bg="pu1", at=6.5, cam=(0.6, 0.5, 1.0), then=[dict(bg="pu4", at=8.6, cam=(0.57, 0.55, 0.85))]),
    ],
    question="What do people call it where you live?", question_hl={"CALL"}, question_bg="pu2", question_at=9.0, question_cam=(0.42, 0.36, 0.6))
VIDEOS = [
    dict(slug="horse", spec=HORSE, title="Horses Can't Breathe Through Their Mouths 🐴 #shorts",
         description="Why can't horses breathe through their mouths?\nA horse's long soft palate seals its mouth off from its windpipe, so it breathes through its nose, and at a canter or gallop it takes exactly one breath per stride. 🐴 Could you run a mile with your mouth shut?" + END,
         hashtags="#shorts #didyouknow #facts #animals #horse", sources=["https://academic.oup.com/af/article/12/3/15/6608428", "https://thehorse.com/149688/understanding-your-horses-engine-during-exercise/", "https://www.petmd.com/horse/why-horses-cant-breathe-through-their-mouths"]),
    dict(slug="lies3", spec=LIES, title="3 Animal Lies You Still Believe (Wolves, Rabbits) 🐺 #shorts",
         description="Do wolves have an alpha? Do all penguins live in snow? Should rabbits eat carrots?\nMost wild wolf packs are families led by the parents, African penguins live on beaches, and carrots are only an occasional sugary treat for rabbits. 🐺 Which one did you learn from a cartoon?" + END,
         hashtags="#shorts #didyouknow #facts #animals #wolf", sources=["https://pubs.usgs.gov/publication/1001725", "https://www.scientificamerican.com/article/is-the-alpha-wolf-idea-a-myth/", "https://www.pbs.org/wnet/nature/the-world-of-penguins-flightless-wonders/1914", "https://seaworld.org/animals/facts/birds/galapagos-penguin", "https://www.rspca.org.uk/adviceandwelfare/pets/rabbits/diet/myths"]),
    dict(slug="puma", spec=PUMA, title="Puma, Cougar, Mountain Lion: 1 Cat, 40+ Names 🐾 #shorts",
         description="What's the difference between a puma, a cougar and a mountain lion? Nothing\nThey're all Puma concolor, which holds the Guinness World Record for the mammal with the most names, over 40 in English alone. 🐾 What do people call it where you live?" + END,
         hashtags="#shorts #didyouknow #facts #animals #cougar", sources=["https://guinnessworldrecords.com/world-records/78143-mammal-with-the-most-names", "https://nwf.org/Educational-Resources/Wildlife-Guide/Mammals/Mountain-Lion", "https://animals.sandiegozoo.org/animals/mountain-lion-puma-cougar"]),
]
