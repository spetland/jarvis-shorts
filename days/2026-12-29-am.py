"""Dec 29: tigers look green to deer, 3 Animal Lies #4, elephants may use names."""
DAY = "2026-12-29-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
# ti6deer = red-green colour-blind simulation (deuteranopia matrix, tinted slightly greener); ch1slow = ch1 from 0.45 s at 1/1.3 speed:
# ffmpeg -i ti6.mp4 -vf colorchannelmixer=rr=.30:rg=.70:rb=-.18:gr=.29:gg=.70:gb=.05:br=-.012:bg=.043:bb=.90 ti6deer.mp4
TIGER = dict(
    clips={k: C(k) for k in ("ti1", "ti3", "ti4", "ti5", "ti6", "ti6deer", "de3")}, music=0, hook_text="To a deer, this tiger looks green.",
    scenes=[
        dict(voice="To a deer, this tiger looks green.", hl={"GREEN"}, bg="ti1", at=0.5, cam=(0.5, 0.5, 1.0)),
        dict(voice="That loud orange coat is actually camouflage.", hl={"CAMOUFLAGE"}, bg="ti4", at=1.2, cam=(0.72, 0.5, 1.0), drop=0.08),
        dict(voice="Deer can't tell orange from green.", hl={"ORANGE", "GREEN"}, bg="de3", at=8.4, cam=(0.72, 0.5, 1.0)),
        dict(voice="So a hunting tiger looks more like this.", hl={"THIS"}, bg="ti6deer", at=3.2, cam=(0.72, 0.5, 1.0)),
        dict(voice="Why not just be green? Because mammals can't grow green fur.", hl={"MAMMALS", "GREEN", "FUR"},
             bg="ti5", at=8.6, cam=(0.52, 0.5, 0.8), drop=0.08, then=[dict(bg="ti6", at=5.0, cam=(0.74, 0.5, 1.0))]),
    ],
    question="Honestly, would you spot a tiger in tall grass?", question_hl={"SPOT", "TIGER"}, question_bg="ti6", question_at=2.6, question_cam=(0.66, 0.5, 1.0))
LIES = dict(
    clips={k: C(k) for k in ("ca1", "ca3", "pi2", "pi3", "ch1slow", "ch3", "ch5")}, music=3, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="ca3", at=0.0, cam=(0.5, 0.5, 1.0), drop=0.06),
        dict(voice="Lie one: cats need milk. Most grown cats can't digest it well, and it can upset their stomachs.", hl={"MILK", "DIGEST"},
             bg="ca1", at=5.5, cam=(0.5, 0.5, 1.0), then=[dict(bg="ca3", at=4.4, cam=(0.5, 0.5, 1.0))]),
        dict(voice="Lie two: pigs are filthy. They barely sweat, so mud is their air conditioning and their sunscreen.", hl={"PIGS", "MUD", "SUNSCREEN"},
             bg="pi2", at=8.6, cam=(0.57, 0.5, 1.0), then=[dict(bg="pi3", at=10.8, cam=(0.6, 0.5, 1.0), drop=0.06)]),
        dict(voice="Lie three: chimps are monkeys. They're apes, and they have no tail.", hl={"CHIMPS", "APES"},
             bg="ch3", at=5.0, cam=(0.45, 0.55, 0.8), then=[dict(bg="ch5", at=10.0, cam=(0.57, 0.43, 0.75))]),
        dict(voice="They're even closer family to you than to any monkey.", hl={"FAMILY", "YOU"}, bg="ch1slow", at=0.0, cam=(0.5, 0.5, 1.0), drop=0.06),
    ],
    question="Which of these did you grow up believing?", question_hl={"BELIEVING"}, question_bg="pi2", question_at=5.0, question_cam=(0.6, 0.5, 1.0))
ELEPHANT = dict(
    clips={k: C(k) for k in ("el1", "el2", "el4", "el5", "el7", "el8")}, music=2, sponsor_pos="left", hook_text="Elephants may call each other by name.",
    scenes=[
        dict(voice="Elephants may call each other by name.", hl={"NAME"}, bg="el8", at=8.0, cam=(0.76, 0.5, 1.0)),
        dict(voice="A computer found the clue, hidden in their deep rumbles.", hl={"RUMBLES"}, bg="el7", at=3.2, cam=(0.5, 0.5, 1.0)),
        dict(voice="Played back in the wild, elephants reacted more to calls meant for them.", hl={"REACTED", "THEM"},
             bg="el5", at=0.8, cam=(0.57, 0.5, 1.0), then=[dict(bg="el2", at=8.4, cam=(0.42, 0.5, 1.0))]),
        dict(voice="And they don't seem to copy each other's sounds. They may invent names, like we do.", hl={"INVENT", "NAMES"},
             bg="el1", at=3.0, cam=(0.45, 0.62, 0.75), then=[dict(bg="el4", at=4.0, cam=(0.5, 0.5, 1.0))]),
    ],
    question="Does your pet really know its own name?", question_hl={"PET", "NAME"}, question_bg="el8", question_at=1.0, question_cam=(0.33, 0.5, 1.0))
VIDEOS = [
    dict(slug="tiger", spec=TIGER, title="Tigers Look Green to Deer, Not Orange 🐅 #shorts",
         description="Why are tigers orange? Because deer can't see it\nDeer are red-green colorblind, so an orange tiger blends into green grass, and mammals can't grow green fur. The color-shifted clip is a simulation. 🐅 Honestly, would you spot a tiger in tall grass?" + END,
         hashtags="#shorts #didyouknow #facts #animals #tiger", sources=["https://www.livescience.com/why-are-tigers-orange", "https://core.ac.uk/download/195284461.pdf"]),
    dict(slug="lies4", spec=LIES, title="3 Animal Lies You Still Believe (Cats, Pigs) 🐷 #shorts",
         description="Do cats need milk? Are pigs dirty? Are chimps monkeys?\nMost adult cats struggle to digest milk, pigs use mud to cool off and block the sun, and chimpanzees are apes more closely related to us than to monkeys. 🐷 Which of these did you grow up believing?" + END,
         hashtags="#shorts #didyouknow #facts #animals #cats", sources=["https://www.pdsa.org.uk/what-we-do/blog/vet-qa-can-cats-drink-milk", "https://extension.missouri.edu/news/sweating-like-a-pig", "https://www.news.janegoodall.org/2018/06/27/chimps-humans-monkeys-whats-difference"]),
    dict(slug="elephantname", spec=ELEPHANT, title="Elephants May Call Each Other by Name 🐘 #shorts",
         description="Do elephants have names for each other? A 2024 study says probably\nWild African elephants in Kenya reacted more strongly to recorded calls originally addressed to them, and the calls don't seem to be imitations. 🐘 Does your pet really know its own name?" + END,
         hashtags="#shorts #didyouknow #facts #animals #elephant", sources=["https://www.npr.org/2024/06/07/nx-s1-4994426/wild-elephants-individual-names", "https://newsmediarelations.colostate.edu/2024/06/10/elephants-have-names-for-each-other-like-people-do-new-study-shows/", "https://gwern.net/doc/psychology/linguistics/2024-pardo.pdf"]),
]
