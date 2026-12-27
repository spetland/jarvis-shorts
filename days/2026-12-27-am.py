"""Dec 27: brown bear hump, 3 Animal Lies #2, kangaroo fifth leg."""
DAY = "2026-12-27-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
BEAR = dict(
    clips={k: C(k) for k in ("gc1", "gc2", "gc3", "gc4", "gb2")}, music=3, sponsor_pos="left", hook_text="A brown bear's hump isn't fat.",
    scenes=[
        dict(voice="A brown bear's hump isn't fat.", hl={"HUMP"}, bg="gc3", at=0.1, cam=(0.5, 0.5, 1.0)),
        dict(voice="It's solid muscle, built for one big job.", hl={"MUSCLE"}, bg="gc1", at=3.0, cam=(0.45, 0.5, 0.95)),
        dict(voice="It powers claws up to four inches long.", hl={"CLAWS", "FOUR"}, bg="gc4", at=12.0, cam=(0.4, 0.5, 0.85)),
        dict(voice="Together they rip up the ground for roots and bulbs.", hl={"ROOTS"}, bg="gc1", at=12.3, cam=(0.5, 0.55, 0.9)),
        dict(voice="And before winter, a grizzly can dig out a ton of dirt for its den.", hl={"TON"},
             bg="gc2", at=5.0, cam=(0.52, 0.45, 0.85), then=[dict(bg="gc3", at=12.4, cam=(0.4, 0.5, 0.9))]),
    ],
    question="How long would that take you with a shovel?", question_hl={"SHOVEL"}, question_bg="gb2", question_at=8.5, question_cam=(0.48, 0.45, 0.95))
LIES = dict(
    clips={k: C(k) for k in ("do1", "do2", "do4", "sh1", "sh3", "sh5", "ko1", "ko2", "wo1")}, music=1, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="do4", at=2.0, cam=(0.5, 0.5, 1.0)),
        dict(voice="Lie one: dogs only see black and white. They see blue and yellow just fine. Red is the tricky one.", hl={"BLUE", "YELLOW", "RED"},
             bg="do1", at=4.0, cam=(0.48, 0.5, 1.0), then=[dict(bg="do2", at=4.6, cam=(0.42, 0.5, 1.0))]),
        dict(voice="Lie two: sharks die if they stop swimming. Some would, but this reef shark rests on the seafloor, pumping water over its gills.", hl={"RESTS", "GILLS"},
             bg="sh5", at=5.0, cam=(0.52, 0.5, 1.0), then=[dict(bg="sh1", at=2.0, cam=(0.52, 0.5, 0.9)), dict(bg="sh3", at=3.0, cam=(0.36, 0.5, 0.9))]),
        dict(voice="Lie three: koalas are bears. They're marsupials, and their babies grow up in a pouch.", hl={"MARSUPIALS", "POUCH"},
             bg="ko1", at=8.6, cam=(0.5, 0.5, 1.0), then=[dict(bg="ko2", at=3.0, cam=(0.45, 0.45, 0.8))]),
        dict(voice="And their closest living relative? This wombat.", hl={"WOMBAT"}, bg="wo1", at=1.5, cam=(0.5, 0.45, 1.0)),
    ],
    question="Which lie did you believe the longest?", question_hl={"LONGEST"}, question_bg="do1", question_at=0.5, question_cam=(0.52, 0.5, 1.0))
ROO = dict(
    clips={k: C(k) for k in ("ka1", "ka2", "ka3", "ka5", "ka6", "ka7", "ka9")}, music=0, hook_text="Kangaroos walk on five legs.",
    scenes=[
        dict(voice="Kangaroos walk on five legs.", hl={"FIVE"}, bg="ka6", at=1.6, cam=(0.5, 0.5, 1.0)),
        dict(voice="At speed, they hop. But slow down, and something strange happens.", hl={"STRANGE"},
             bg="ka9", at=1.0, cam=(0.57, 0.6, 0.85), then=[dict(bg="ka3", at=11.5, cam=(0.5, 0.5, 0.9))]),
        dict(voice="The tail plants on the ground like an extra leg.", hl={"TAIL"}, bg="ka5", at=12.7, cam=(0.49, 0.5, 0.9)),
        dict(voice="Scientists measured kangaroo steps to see if it helps.", hl={"MEASURED"}, bg="ka1", at=5.0, cam=(0.5, 0.55, 0.9)),
        dict(voice="It pushes as hard as the other four legs combined.", hl={"FOUR", "COMBINED"}, bg="ka7", at=1.2, cam=(0.58, 0.5, 1.0)),
    ],
    question="If you had a tail, what would you use it for?", question_hl={"TAIL"}, question_bg="ka2", question_at=7.5, question_cam=(0.47, 0.5, 1.0))
VIDEOS = [
    dict(slug="bearhump", spec=BEAR, title="A Grizzly Bear's Hump Isn't Fat 🐻 #shorts",
         description="Why do grizzly bears have a hump?\nThe shoulder hump on grizzlies and other brown bears is muscle that powers their digging claws, and a grizzly can move up to a ton of material when it digs its den. 🐻 How long would that take you with a shovel?" + END,
         hashtags="#shorts #didyouknow #facts #animals #bear", sources=["https://www.nps.gov/noca/learn/nature/grizzly-bears.htm", "https://www.nps.gov/yell/learn/nature/bear.htm", "https://www.nps.gov/articles/bear-identification.htm", "https://parks.canada.ca/pn-np/bc/yoho/nature/conservation/especes-species/ours-bears"]),
    dict(slug="lies2", spec=LIES, title="3 Animal Lies You Still Believe (Dogs, Sharks) 🐶 #shorts",
         description="Do dogs see in black and white? Do sharks die if they stop swimming? Are koalas bears?\nDogs see blue and yellow, some sharks rest on the seafloor, and koalas are marsupials related to wombats. 🐶 Which lie did you believe the longest?" + END,
         hashtags="#shorts #didyouknow #facts #animals #dogs", sources=["https://www.akc.org/expert-advice/health/are-dogs-color-blind/", "https://www.amnh.org/explore/news-blogs/sharks-rays-myths", "https://oceana.org/marine-life/whitetip-reef-shark/", "https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/whitetip-reef-shark/", "https://animals.sandiegozoo.org/node/93", "https://www.pbs.org/wnet/nature/cracking-the-koala-code-koala-fact-sheet/7681"]),
    dict(slug="kangaroo", spec=ROO, title="Kangaroos Actually Walk on 5 Legs 🦘 #shorts",
         description="How do kangaroos walk? With their tail\nWhen a kangaroo moves slowly, its tail pushes on the ground like a fifth leg, giving as much forward push as its other four legs combined. 🦘 If you had a tail, what would you use it for?" + END,
         hashtags="#shorts #didyouknow #facts #animals #kangaroo", sources=["https://pmc.ncbi.nlm.nih.gov/articles/PMC4126630", "https://www.sciencenews.org/blog/wild-things/red-kangaroos-tail-acts-fifth-leg", "https://www.eurekalert.org/news-releases/514076"]),
]
