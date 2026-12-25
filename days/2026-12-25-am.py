"""Dec 25 launch: real clips (Pexels, ids in clips/2026-12-25-am/credits.json), instant hook, question ending."""
DAY = "2026-12-25-am"
VOICE = "am_adam"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Follow for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
LION = dict(
    clips={"face": C("li3"), "walk": C("li6"), "she": C("li7"), "tiger": C("ti1")}, music=3, hook_text="Lions don't live in the jungle.",
    scenes=[
        dict(voice="Lions don't live in the jungle.", hl={"JUNGLE"}, bg="face", at=1.0, cam=(0.42, 0.5, 1.0)),
        dict(voice="The so-called king of the jungle actually rules the open grasslands of Africa.", hl={"GRASSLANDS"}, bg="walk", at=0.5, cam=(0.42, 0.5, 1.0)),
        dict(voice="Open country makes prey easier to stalk, and lionesses do most of the hunting.", hl={"LIONESSES"}, bg="she", at=3.0, cam=(0.5, 0.5, 1.0), drop=0.06),
        dict(voice="The big cat you'll really find in the jungle is the tiger.", hl={"TIGER"}, bg="tiger", at=1.0, cam=(0.5, 0.5, 1.0), drop=0.12),
    ],
    question="So who deserves the crown, the lion or the tiger?", question_hl={"LION", "TIGER"}, question_bg="face", question_at=11.0, question_cam=(0.44, 0.5, 1.0))
PANDA = dict(
    clips={"eat": C("pa1"), "nap": C("pa7")}, music=2, hook_text="Pandas are terrible at digesting bamboo.",
    scenes=[
        dict(voice="Pandas are terrible at digesting bamboo.", hl={"TERRIBLE"}, bg="eat", at=5.5, cam=(0.55, 0.5, 1.0), drop=0.14),
        dict(voice="It's almost all they eat, but their gut is built more like a meat eater's.", hl={"MEAT"}, bg="eat", at=7.8, cam=(0.55, 0.5, 1.0), drop=0.15),
        dict(voice="They only digest about 17 percent of it, so they can spend 14 hours a day eating.", hl={"17", "14"}, bg="eat", at=16.0, cam=(0.575, 0.5, 1.0), drop=0.12),
        dict(voice="And after all that chewing, it's nap time.", hl={"NAP"}, bg="nap", at=1.0, cam=(0.55, 0.5, 0.9)),
    ],
    question="Could you eat the same food every single day?", question_hl={"SAME", "FOOD"}, question_bg="eat", question_at=20.5, question_cam=(0.565, 0.5, 1.0), question_drop=0.12)
GORILLA = dict(
    clips={"face": C("go8"), "wild": C("go9"), "sit": C("go3")}, music=1, hook_text="Gorillas have nose prints.",
    scenes=[
        dict(voice="Gorillas have nose prints.", hl={"NOSE", "PRINTS"}, bg="face", at=5.0, cam=(0.42, 0.5, 1.0)),
        dict(voice="The wrinkles on a gorilla's nose form a pattern, a bit like your fingerprint.", hl={"FINGERPRINT"}, bg="face", at=7.5, cam=(0.43, 0.46, 0.65)),
        dict(voice="Dian Fossey sketched them to tell wild mountain gorillas apart, and researchers still use them today.", hl={"SKETCHED"}, bg="wild", at=7.0, cam=(0.56, 0.5, 0.85), drop=0.06),
        dict(voice="Trackers spend months learning the nose of every gorilla they follow!", hl={"MONTHS"}, bg="sit", at=4.5, cam=(0.53, 0.5, 1.0), drop=0.1),
    ],
    question="What would you name this gorilla?", question_hl={"NAME"}, question_bg="face", question_at=11.0, question_cam=(0.43, 0.5, 1.0))
VIDEOS = [
    dict(slug="gorilla", spec=GORILLA, title="Gorillas Have Nose Prints, Like Your Fingerprints 🦍 #shorts",
         description="How do scientists tell gorillas apart? By their noses\nThe wrinkles on a gorilla's nose form a pattern called a noseprint, and researchers have used them since Dian Fossey's day to identify wild mountain gorillas. 🦍 What would you name this gorilla?" + END,
         hashtags="#shorts #didyouknow #facts #animals #gorilla",
         sources=["https://gorillafund.org/karisoke-research-center/noseprints-used-identify-gorillas/", "https://igcp.org/updates/fingerprints-are-to-humans-as-nose-prints-are-to-gorillas/"]),
    dict(slug="panda", spec=PANDA, title="Pandas Only Digest 17% of the Bamboo They Eat 🐼 #shorts",
         description="Why do pandas eat all day?\nA giant panda's gut is more like a carnivore's than a plant eater's, so it digests only about 17% of its bamboo and can spend up to 14 hours a day eating. 🐼 Could you eat the same food every single day?" + END,
         hashtags="#shorts #didyouknow #facts #animals #panda",
         sources=["https://nationalzoo.si.edu/animals/giant-panda", "https://www.nationalgeographic.com/science/article/111017-pandas-bamboo-bacteria-plants-meat-bears-animals-science"]),
    dict(slug="lion", spec=LION, title="Lions Don't Actually Live in the Jungle 🦁 #shorts",
         description="Where do lions live? Not in the jungle\nThe \"king of the jungle\" really prefers open grasslands and savannas, where prey is easier to stalk. The big cat you'll find in the jungle is the tiger. 🦁 So who deserves the crown, the lion or the tiger?" + END,
         hashtags="#shorts #didyouknow #facts #animals #lion",
         sources=["https://www.worldwildlife.org/species/lion/", "https://www.pbs.org/wnet/nature/elsas-legacy-the-born-free-story-lion-facts/6183/", "https://nationalzoo.si.edu/animals/tiger"]),
]
