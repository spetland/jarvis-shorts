"""Jan 2: zoos give cheetahs dogs, camels come from North America, 3 Animal Lies #8."""
DAY = "2027-01-02-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
CHEETAH = dict(
    clips={k: C(k) for k in ("ch1", "ch2", "ch3", "ch7", "dg1", "dg5", "dg6")}, music=1, hook_text="Zoos give cheetahs their own dogs.",
    scenes=[
        dict(voice="Zoos give cheetahs their own dogs.", hl={"CHEETAHS", "DOGS"}, bg="ch2", at=2.4, cam=(0.44, 0.0, 0.92)),
        dict(voice="Not for dinner. Often, it's a friend for life.", hl={"DINNER", "FRIEND"}, bg="dg5", at=5.5, cam=(0.5, 0.0, 0.9)),
        dict(voice="The fastest animal on land is shy and easily spooked.", hl={"FASTEST", "SHY", "SPOOKED"}, bg="ch3", at=11.5, cam=(0.46, 0.58, 0.75)),
        dict(voice="But if the dog stays calm, the cheetah does too.", hl={"DOG", "CALM"}, bg="dg6", at=2.2, cam=(0.55, 0.5, 1.0),
             then=[dict(bg="ch7", at=1.2, cam=(0.5, 0.5, 1.0))]),
        dict(voice="The goal? Cheetahs relaxed enough to have cubs of their own.", hl={"RELAXED", "CUBS"}, bg="ch1", at=3.2, cam=(0.47, 0.5, 1.0),
             then=[dict(bg="ch1", at=3.4, cam=(0.88, 0.5, 1.0))]),
    ],
    question="Would your dog be brave enough for this job?", question_hl={"DOG", "BRAVE"}, question_bg="dg1", question_at=4.0, question_cam=(0.5, 0.5, 1.0))
CAMEL = dict(
    clips={k: C(k) for k in ("ca2", "ca16", "ca17", "ca9", "ca18", "ll4", "sn1")}, music=3, hook_text="Camels are originally from North America.",
    scenes=[
        dict(voice="Camels are originally from North America.", hl={"CAMELS", "NORTH", "AMERICA"}, bg="ca2", at=3.4, cam=(0.45, 0.5, 1.0)),
        dict(voice="Their family started there about 45 million years ago.", hl={"45", "MILLION"}, bg="ca16", at=1.0, cam=(0.46, 0.5, 0.66)),
        dict(voice="Some walked to Asia. Others went south and became llamas.", hl={"ASIA", "LLAMAS"}, bg="ca18", at=8.0, cam=(0.5, 0.5, 0.9),
             then=[dict(bg="ll4", at=2.0, cam=(0.47, 0.5, 1.0))]),
        dict(voice="One giant camel even lived in the snowy Arctic.", hl={"GIANT", "SNOWY", "ARCTIC"}, bg="sn1", at=1.0, cam=(0.45, 0.5, 1.0)),
        dict(voice="So that hump may have evolved for winter, not the desert.", hl={"HUMP", "WINTER"}, bg="ca9", at=0.1, cam=(0.42, 0.5, 1.0),
             then=[dict(bg="ca17", at=2.6, cam=(0.52, 0.52, 0.66))]),
    ],
    question="Should America bring camels back?", question_hl={"AMERICA", "CAMELS"}, question_bg="ca2", question_at=10.5, question_cam=(0.47, 0.5, 1.0))
LIES = dict(
    clips={k: C(k) for k in ("do3", "do11", "do5", "du1", "du5", "du6", "be1", "be5", "be6", "be8")}, music=2, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="du6", at=12.3, cam=(0.56, 0.5, 1.0)),
        dict(voice="Lie one: dolphins are always smiling. That grin is just the shape of their jaw.", hl={"DOLPHINS", "SMILING", "JAW"},
             bg="do5", at=3.1, cam=(0.5, 0.5, 1.0), then=[dict(bg="do3", at=2.7, cam=(0.17, 0.5, 1.0)), dict(bg="do11", at=0.2, cam=(0.42, 0.5, 1.0))]),
        dict(voice="Lie two: a duck's quack doesn't echo. Scientists tested one. It does, just very quietly.", hl={"QUACK", "ECHO", "QUIETLY"},
             bg="du5", at=6.5, cam=(0.25, 0.5, 1.0), then=[dict(bg="du1", at=7.0, cam=(0.55, 0.5, 1.0)), dict(bg="du5", at=11.0, cam=(0.28, 0.5, 1.0))]),
        dict(voice="Lie three: every bee dies after it stings. Honeybees do.", hl={"BEE", "DIES", "HONEYBEES"}, bg="be5", at=3.6, cam=(0.58, 0.5, 1.0),
             then=[dict(bg="be6", at=0.4, cam=(0.53, 0.5, 1.0))]),
        dict(voice="But a bumblebee can sting you again and again.", hl={"BUMBLEBEE", "AGAIN"}, bg="be1", at=3.2, cam=(0.5, 0.5, 0.85)),
    ],
    question="What's the worst thing that ever stung you?", question_hl={"WORST", "STUNG"}, question_bg="be8", question_at=6.0, question_cam=(0.7, 0.5, 0.9))
VIDEOS = [
    dict(slug="cheetahdogs", spec=CHEETAH, title="Why Zoos Give Cheetahs Their Own Dogs 🐆 #shorts",
         description="Why do zoos pair cheetahs with dogs?\nCheetahs are naturally shy, so some zoos raise them alongside a companion dog. The cat takes its cues from the calmer dog, which helps it feel relaxed enough to breed. 🐶 Would your dog be brave enough for this job?" + END,
         hashtags="#shorts #didyouknow #facts #animals #cheetah", sources=["https://www.nbclosangeles.com/news/local/dogs-make-fine-companions-for-cheetahs-at-san-diego-zoo/2055861/", "https://blogs.sandiegozoo.org/?p=124276", "https://www.smithsonianmag.com/smart-news/a-lonely-cheetah-cub-at-an-australian-zoo-now-has-an-unlikely-best-friend-a-puppy-180987079/"]),
    dict(slug="camelamerica", spec=CAMEL, title="Camels Are Originally From North America 🐪 #shorts",
         description="Where do camels come from?\nThe camel family began in North America about 45 million years ago. Some crossed a land bridge into Asia, others headed south and became llamas, and a giant camel lived in the Arctic 3.5 million years ago. Scientists think the hump may have helped with long winters. 🐪 Should America bring camels back?" + END,
         hashtags="#shorts #didyouknow #facts #animals #camel", sources=["https://www.nps.gov/articles/000/the-camels.htm", "https://www.nature.com/articles/ncomms2516", "https://www.npr.org/sections/thetwo-way/2013/03/07/173653904/fossils-suggest-giant-relatives-of-modern-camels-roamed-the-canadian-arctic"]),
    dict(slug="lies8", spec=LIES, title="3 Animal Lies You Still Believe (Dolphins, Bees) 🐬 #shorts",
         description="Are dolphins always smiling? Does a duck's quack echo? Do all bees die after stinging?\nA dolphin's grin is the shape of its jaw, a duck's quack does echo (it's just hard to hear), and bumblebees have smooth stingers they can use more than once. 🐝 What's the worst thing that ever stung you?" + END,
         hashtags="#shorts #didyouknow #facts #animals #dolphin", sources=["https://www.worldanimalprotection.org.nz/news/do-dolphins-smile", "https://www.snopes.com/critters/wild/duckecho.asp", "https://beespotter.mste.illinois.edu/topics/stings/", "https://ucanr.edu/blog/bug-squad/article/why-do-honey-bees-die-when-they-sting"]),
]
