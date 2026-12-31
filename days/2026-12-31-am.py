"""Dec 31: 3 Animal Lies #6, jaguar vs leopard, red pandas aren't panda bears."""
DAY = "2026-12-31-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
LIES = dict(
    clips={k: C(k) for k in ("sl1", "sl2", "sl5", "mo1", "mo2", "to1", "to3", "to4")}, music=0, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="sl2", at=8.3, cam=(0.46, 0.64, 0.7)),
        dict(voice="Lie one: sloths sleep all day. In the wild, they get less than ten hours.", hl={"SLOTHS", "TEN", "HOURS"},
             bg="sl5", at=2.0, cam=(0.5, 0.55, 0.85), then=[dict(bg="sl1", at=10.5, cam=(0.45, 0.5, 1.0))]),
        dict(voice="Lie two: mice love cheese. Given a choice, they'd usually rather have seeds, or something sweet.", hl={"MICE", "CHEESE", "SEEDS"},
             bg="mo1", at=11.6, cam=(0.56, 0.5, 1.0), then=[dict(bg="mo2", at=2.5, cam=(0.34, 0.67, 0.65))]),
        dict(voice="Lie three: touching a toad gives you warts.", hl={"TOAD", "WARTS"}, bg="to1", at=2.0, cam=(0.52, 0.5, 0.8)),
        dict(voice="But warts come from a human virus. Those bumps are glands, and some ooze poison.", hl={"VIRUS", "GLANDS", "POISON"}, bg="to4", at=0.3, cam=(0.45, 0.45, 0.9),
             then=[dict(bg="to4", at=2.6, cam=(0.55, 0.5, 0.6))]),
    ],
    question="Would you ever pick up a toad?", question_hl={"YOU", "TOAD"}, question_bg="to3", question_at=1.0, question_cam=(0.66, 0.5, 1.0))
JAGUAR = dict(
    clips={k: C(k) for k in ("ja1", "ja2", "ja4", "ja5", "ja8", "ja6")}, music=2, hook_text="This is not a leopard.",
    scenes=[
        dict(voice="This is not a leopard.", hl={"NOT", "LEOPARD"}, bg="ja1", at=2.5, cam=(0.45, 0.46, 0.8)),
        dict(voice="It's a jaguar, and the proof is hiding in its coat.", hl={"JAGUAR", "COAT"}, bg="ja8", at=5.0, cam=(0.52, 0.52, 0.62)),
        dict(voice="Jaguars often have little dots inside their spots.", hl={"DOTS", "INSIDE"}, bg="ja2", at=2.5, cam=(0.75, 0.42, 0.5)),
        dict(voice="A leopard's spots are usually empty.", hl={"LEOPARD'S", "EMPTY"}, bg="ja6", at=9.0, cam=(0.47, 0.58, 0.8)),
        dict(voice="And for its size, a jaguar has the strongest bite of any big cat.", hl={"STRONGEST", "BITE"}, bg="ja4", at=4.0, cam=(0.54, 0.65, 0.7),
             then=[dict(bg="ja1", at=0.2, cam=(0.42, 0.36, 0.6))]),
    ],
    question="Now look closely: which cat is this?", question_hl={"WHICH", "CAT"}, question_bg="ja5", question_at=11.0, question_cam=(0.45, 0.5, 1.0))
REDPANDA = dict(
    clips={k: C(k) for k in ("rp2", "rp4", "rp5", "rp6", "rp10", "gp1", "gp2")}, music=3, sponsor_pos="right", hook_text="Red pandas aren't panda bears.",
    scenes=[
        dict(voice="Red pandas aren't panda bears.", hl={"AREN'T", "BEARS"}, bg="rp2", at=4.5, cam=(0.58, 0.425, 0.85)),
        dict(voice="Giant pandas are bears, but this climber isn't even close.", hl={"GIANT", "BEARS", "CLIMBER"}, bg="gp2", at=0.8, cam=(0.45, 0.65, 0.7),
             then=[dict(bg="rp6", at=6.0, cam=(0.70, 0.5, 1.0))]),
        dict(voice="Its nearest relatives are raccoons, skunks and weasels.", hl={"RACCOONS", "SKUNKS", "WEASELS"}, bg="rp10", at=11.5, cam=(0.5, 0.5, 1.0)),
        dict(voice="They both eat bamboo, so who borrowed whose name?", hl={"BAMBOO", "NAME"}, bg="rp4", at=9.5, cam=(0.47, 0.5, 1.0),
             then=[dict(bg="gp1", at=10.5, cam=(0.60, 0.5, 1.0))]),
        dict(voice="The giant panda did. The red panda was named 44 years earlier.", hl={"GIANT", "44", "YEARS"}, bg="gp2", at=5.5, cam=(0.45, 0.5, 1.0),
             then=[dict(bg="rp5", at=11.8, cam=(0.5, 0.55, 0.7))]),
    ],
    question="So which one is the real panda?", question_hl={"REAL", "PANDA"}, question_bg="rp2", question_at=1.0, question_cam=(0.56, 0.5, 1.0))
VIDEOS = [
    dict(slug="lies6", spec=LIES, title="3 Animal Lies You Still Believe (Sloths, Mice) 🦥 #shorts",
         description="Do sloths sleep all day? Do mice love cheese? Do toads give you warts?\nWild sloths sleep under 10 hours a day, mice usually prefer grains and sweet foods, and a toad's bumps are glands (warts come from a human virus). 🦥 Would you ever pick up a toad?" + END,
         hashtags="#shorts #didyouknow #facts #animals #sloth", sources=["https://www.mpg.de/567312/pressRelease20080521", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4044746", "https://www.livescience.com/do-mice-really-like-cheese", "https://animals.howstuffworks.com/animal-facts/do-mice-really-love-cheese.htm", "https://dupageforest.org/blog/frog-warts-myth", "https://www.reconnectwithnature.org/news-events/the-buzz/myth-buster-frogs-and-toad-don-t-cause-warts/"]),
    dict(slug="jaguar", spec=JAGUAR, title="This Is Not a Leopard. Look at the Spots 🐆 #shorts",
         description="Jaguar or leopard? How to tell them apart\nJaguars often have small dots inside their rosettes, while a leopard's are usually empty, and a jaguar has the strongest bite of any big cat for its size. 🐆 Now look closely at the last clip: which cat is this?" + END,
         hashtags="#shorts #didyouknow #facts #animals #jaguar", sources=["https://panthera.org/blog-post/wild-cats-101-jaguars-vs-leopards", "https://www.nationalgeographic.com/animals/article/animals-big-cats-jaguars-leopards", "https://www.guinnessworldrecords.com/world-records/404081-highest-bite-force-in-a-big-cat-in-proportion-to-body-size"]),
    dict(slug="redpanda", spec=REDPANDA, title="Red Pandas Aren't Bears, but They Were Named First 🐾 #shorts",
         description="Are red pandas related to giant pandas?\nNot closely: giant pandas are bears, while red pandas are the last of their own family, nearer to raccoons, skunks and weasels. Scientists named the red panda in 1825 and the giant panda in 1869. 🐾 So which one is the real panda?" + END,
         hashtags="#shorts #didyouknow #facts #animals #redpanda", sources=["https://www.nationalgeographic.com/animals/article/red-panda-bear-or-not", "https://ielc.libguides.com/sdzg/factsheets/redpanda/taxonomy", "https://www.livescience.com/57312-red-pandas.html", "https://gbif.org/species/113392444"]),
]
