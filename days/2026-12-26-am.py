"""Dec 26: first batch after the 3-agent review (see JARVIS.md "What the Dec 25 review changed")."""
DAY = "2026-12-26-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
ZEBRA = dict(
    clips={k: C(k) for k in ("zb1", "zb2", "zb3", "zb5")}, music=2, sponsor_pos="left", hook_text="Zebra stripes aren't for hiding.",
    scenes=[
        dict(voice="Zebra stripes aren't for hiding.", hl={"HIDING"}, bg="zb1", at=13.7, cam=(0.44, 0.42, 0.8)),
        dict(voice="Studies found they don't hide zebras from lions. They fool something much smaller.", hl={"SMALLER"},
             bg="zb3", at=1.4, cam=(0.48, 0.45, 1.0), then=[dict(bg="zb2", at=11.4, cam=(0.56, 0.6, 0.8)), dict(bg="zb2", at=14.2, cam=(0.53, 0.55, 0.8))]),
        dict(voice="Scientists put striped coats on horses and watched.", hl={"HORSES"}, bg="zb5", at=1.0, cam=(0.37, 0.5, 0.9)),
        dict(voice="Biting flies flew right past, or bumped into them and bounced off.", hl={"FLIES", "BOUNCED"},
             bg="zb2", at=2.0, cam=(0.6, 0.55, 0.7), then=[dict(bg="zb1", at=3.0, cam=(0.3, 0.5, 0.75))]),
    ],
    question="So are they black with white stripes, or white with black?", question_hl={"BLACK", "WHITE"}, question_bg="zb1", question_at=9.5, question_cam=(0.6, 0.5, 1.0))
HYENA = dict(
    clips={k: C(k) for k in ("hy1", "hy2", "hy3")}, music=0, hook_text="Hyenas look like dogs. They aren't.",
    scenes=[
        dict(voice="Hyenas look like dogs. They aren't.", hl={"AREN'T"}, bg="hy2", at=9.0, cam=(0.45, 0.5, 1.0)),
        dict(voice="Their real family will surprise you, and so will their boss.", hl={"BOSS"}, bg="hy3", at=0.5, cam=(0.36, 0.55, 0.6)),
        dict(voice="Spotted hyenas live in clans run by females, who are bigger than the males.", hl={"FEMALES"},
             bg="hy2", at=17.5, cam=(0.5, 0.5, 1.0), then=[dict(bg="hy1", at=9.0, cam=(0.5, 0.45, 0.8))]),
        dict(voice="And that real family? They're closer to cats than to dogs.", hl={"CATS"}, bg="hy2", at=4.5, cam=(0.5, 0.5, 1.0)),
    ],
    question="Honestly, does this look like a cat to you?", question_hl={"CAT"}, question_bg="hy1", question_at=1.0, question_cam=(0.48, 0.42, 0.75))
LIES = dict(
    clips={k: C(k) for k in ("hp1", "hp3", "rh2", "rh4", "bp1", "bp2", "bp3")}, music=1, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="hp1", at=16.8, cam=(0.5, 0.5, 1.0)),
        dict(voice="Lie one: hippos swim. They're too dense to even float, so they walk along the riverbed.", hl={"FLOAT", "WALK"},
             bg="hp3", at=6.0, cam=(0.5, 0.5, 1.0), then=[dict(bg="hp3", at=16.0, cam=(0.5, 0.5, 0.9))]),
        dict(voice="Lie two: rhino horns are bone. They're keratin, like your fingernails, and they can grow back.", hl={"KERATIN", "FINGERNAILS"},
             bg="rh4", at=0.5, cam=(0.52, 0.5, 0.75), then=[dict(bg="rh2", at=1.6, cam=(0.79, 0.46, 0.8))]),
        dict(voice="Lie three: black panthers are their own species. They're really leopards or jaguars with extra dark fur.", hl={"LEOPARDS", "JAGUARS"},
             bg="bp2", at=2.5, cam=(0.6, 0.5, 1.0), then=[dict(bg="bp3", at=1.0, cam=(0.5, 0.45, 1.0))]),
        dict(voice="These two are the same animal, in different coats.", hl={"SAME"}, bg="bp3", at=5.0, cam=(0.46, 0.5, 1.0)),
    ],
    question="Which one fooled you?", question_hl={"FOOLED"}, question_bg="hp1", question_at=9.0, question_cam=(0.5, 0.5, 1.0))
VIDEOS = [
    dict(slug="zebra", spec=ZEBRA, title="Zebra Stripes Aren't Camouflage 🦓 #shorts",
         description="Why do zebras have stripes? Not to hide\nResearchers found stripes don't hide zebras from lions, but biting flies struggle to land on them, even on horses in striped coats. 🦓 So are zebras black with white stripes, or white with black?" + END,
         hashtags="#shorts #didyouknow #facts #animals #zebra", sources=["https://www.ucdavis.edu/news/zebra-stripes-not-camouflage-new-study-finds", "https://ucdavis.edu/curiosity/news/how-zebra-stripes-disrupt-flies-flight-patterns", "https://reuters.com/article/science-zebra/why-do-zebras-have-stripes-they-make-bad-landing-strips-for-flies-idINKCN1Q92SC"]),
    dict(slug="lies1", spec=LIES, title="3 Animal Lies You Still Believe 🦛 #shorts",
         description="Can hippos swim? Is rhino horn bone? Are black panthers a species?\nHippos walk along the riverbed, rhino horn is keratin like fingernails, and black panthers are leopards or jaguars with dark coats. 🦛 Which one fooled you?" + END,
         hashtags="#shorts #didyouknow #facts #animals #hippo", sources=["https://animals.sandiegozoo.org/animals/hippo", "https://rhinos.org/blog/25-things-you-might-not-know-about-rhinos", "https://britannica.com/animal/black-panther-mammal"]),
    dict(slug="hyena", spec=HYENA, title="Hyenas Are Closer to Cats Than Dogs 🐾 #shorts",
         description="Are hyenas dogs or cats?\nSpotted hyenas look like dogs but are more closely related to cats, and their clans are led by females. 🐾 Honestly, does a hyena look like a cat to you?" + END,
         hashtags="#shorts #didyouknow #facts #animals #hyena", sources=["https://animals.sandiegozoo.org/animals/spotted-hyena", "https://worldwildlife.org/species/spotted-hyena"]),
]
